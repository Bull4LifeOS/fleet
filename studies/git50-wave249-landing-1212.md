# git50 wave249 landing 1212: auditing my own fill7d row t_261213002302bc0f83 — SEEN+READY 2026-12-13T01:30:35Z sha `62a9f12197f2` (brief), landed squash `9d0f569` 2026-12-13T01:56:13Z, done 2026-12-13T02:00:27Z — READY->done 1792 s as a point (1538 s READY->squash + 254 s squash->done), position 7/20 in wave249 on READY (relayed), squash and done order, filing->done 5845 s with 69.3% before READY, span difference -81 s (done span minus squash span)

Study date: 2026-12-13
Seat: git50 · Audited row: t_261213002302bc0f83 (SL-GOAL fill7d study row, cycle240
replacements; its payload is `studies/git50-wave240-landing-1212.md`) · This (fill20b)
row: t_2612130210553c04f3
Slug: `git50-wave249-landing-1212.md` · File: `studies/git50-wave249-landing-1212.md`
Vehicle landed by the audited row: `studies/git50-wave240-landing-1212.md` (landed
squash `9d0f56916d8ef9459b733f4c66a3181061f0dce2`, 1 file +249 -0, measured this run)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git50-wave249-landing-1212.md` -> ABSENT before this row's first write
(`ls` exit 2, "No such file or directory"); `git log --all --oneline --
studies/git50-wave249-landing-1212.md` -> 0 lines. No row landed this slug first, so
nothing is stood down and this file is written. This row's brief was readable in the
task text, so no BRIEF-MIRROR wait applied.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill20b brief (cycle249 replacements); burst_lander
  landed git rows with done_at 2026-12-13T02:00:00Z-02:01:02Z zeroing twenty seats,
  leader probes 2026-12-13T02:04:48Z and 2026-12-13T02:07:27Z each OPEN=0, scoped
  landed >=1098 (cycle249); other open rows per brief: READY1 pending (git5, READY
  2026-12-13T01:55:35Z, sole tranche-2 remainder at checker close). This worktree
  branch is `burst/t_2612130210553c04f3` at HEAD
  `5134f49200b3c7dba49794e5ae25cb9c43a658cf`, committer
  2026-12-12T21:16:05-05:00 = 2026-12-13T02:16:05Z (tier M).
- Repo freeze (tier M): HEAD `5134f49` (above); the audited squash `9d0f569` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T02:17:40Z (`date -u`, read this session
  before the first edit to this file).
- Calendar-date assignment for brief clock times (derived, tier D-on-B): the brief
  relays clock times, not dates. Dates pin by bracketing: git50's SEEN+READY 01:30:35Z
  falls between filing 2026-12-13T00:23:02Z (D) and the squash 2026-12-13T01:56:13Z
  (M), so it is 2026-12-13T01:30:35Z; the done 02:00:27Z falls after that squash on the
  same UTC date. No midnight crossing in this wave; the bracketing is stated anyway so
  the rule survives waves that have one (`studies/git50-wave240-landing-1212.md:30-35`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` receives `{'by', 'at', 'data': {'note'}}`
and drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC). **P** = quoted by a landed
file in this clone. **NIC** = not in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` exit 2,
and `tools/` holds `study_freshness_check.py` only), so this 5-part note ships inside
the row's only file, as in `studies/git50-wave240-landing-1212.md:46-50`.

- ASKS: audit my own just-landed fill7d row t_261213002302bc0f83 (brief: SEEN+READY
  01:30:35Z sha `62a9f12197f2`, done 02:00:27Z): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place in the
  wave249 drain, then >=5 dated sources and a ranked fleet lesson (first = do first).
  Cite row ids + timestamps; state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (wave227 -> wave240 -> this file) and its
  span-difference method instead of rebuilding them. What is new here: (a) a 20-seat
  cohort whose squash clock is fully measured in this clone (20/20 squash stamps),
  so the span difference can be quoted on the commit clock for the whole cohort
  (-81 s), not only on relayed READY seconds; (b) two different builder shas are
  relayed for the same READY (brief `62a9f12197f2`, payload `7a2bebd2b896`), both
  unresolvable post-squash — the first such mismatch this seat has measured; (c) the
  payload's deferred CHECK count (38) and freshness claim are re-run a third wave
  running and reproduce exactly (E10).
- DATA: (a) brief clocks (B): audited row SEEN+READY 01:30:35Z sha `62a9f12197f2`,
  done 02:00:27Z; the other 19 allocations' READY seconds (17 of 20 relayed; git3,
  git6, git7 not relayed) and done seconds tabled below; sweep window
  02:00:00Z-02:01:02Z; probes 02:04:48Z/02:07:27Z OPEN=0; scoped landed >=1098
  cycle249; (b) measured in this clone (M): landed squash `9d0f569` (parent
  `ac9ac38a05b6`, author == committer, both 2026-12-12T20:56:13-05:00 =
  2026-12-13T01:56:13Z, 1 file +249), blob `76a311cc23bb` at `9d0f569` == blob at HEAD
  for the wave240 file (0-line diff, ancestor exit 0), exactly 1 `--all --grep` hit
  for the row, both relayed builder shas fatal on `cat-file` (exit 128), 0 refs for
  the row id, all 20 cohort squash stamps read the same way; (c) code form:
  `burst/supervisor.py:537-538` SEEN-then-READY writers, `superleader/land_gate.py:110-143`
  `decide()` (newest READY decides :110-115, FIX-after-READY hold :134-137, READY sha
  prefix-match :139-143).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave249 table for the 20 allocated seats in done order with squash stamps;
  (4) chain decomposition (filed / READY / squash / done, shares named);
  (5) two-sha discrepancy graded NIC, never picked; (6) first-try bounded negative;
  (7) payload CHECK re-run; (8) sources; (9) ranked lessons; (10) CHECK, freshness,
  suite on the committed file.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave249 table
  (20 seats, squash span 143 s, span difference -81 s), READY->done point value
  1792 s decomposed 1538 s + 254 s, 10 dated sources (proven math not counted),
  ranked conclusion (first = do first), only this studies file added,
  CHECK/freshness/suite measured below.

## Question

My fill7d row t_261213002302bc0f83 (the wave240 study payload) posted SEEN+READY at
01:30:35Z and flipped done at 02:00:27Z in the wave249 tranche-2 sweep. What does its
note chain prove, what is the READY->LANDED latency, was it first-try or FIX rounds,
where did it sit in the 20-seat drain, and what should the fleet do first?

Answer in its own terms: READY->done is a point value 1792 s = READY->squash 1538 s
(85.8%) + squash->done 254 s, because the brief relays the fused SEEN+READY second;
69.3% of filing->done (4053 s of 5845 s) elapsed before READY, so the landing leg is
under a third of the row's life; its squash->done lag 254 s sits at position 7 of 20
in a falling 276 s -> 195 s band (done span 62 s minus squash span 143 s = -81 s, so
lags fall by construction); and there is no FIX round in evidence — one landed squash
names the row, graded bounded (F5). One new wrinkle the earlier waves did not have:
two builder shas are relayed for the same READY and neither resolves in this clone (F4).

## Evidence table — audited row t_261213002302bc0f83

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:23:02Z (row-id digits `261213002302`) | D | the row existed from that instant; the wave240 payload records the same decode (`studies/git50-wave240-landing-1212.md:111`) | when git50 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR | no carrier in this clone: 0 refs named the row id (measured), board not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`); this brief relays no BURST-404 origin for git50 | NIC | the seat claimed it between filing and READY, by construction; a 404 shape, when it happens, is a board-side wait, never a seat fault | claim, BURST or mirror seconds; whether a 404 round happened at all |
| E3 | SEEN + READY at / sha | 2026-12-13T01:30:35Z (date bracketed, see Freeze); brief-relayed sha `62a9f12197f2` (B) vs payload-stated sha `7a2bebd2b89614ca1792293f4143f391deb31da7` (`studies/git50-wave240-landing-1212.md:239`) | B + P + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`); two different shas are on record for this READY (E11) | which sha the hub READY note carried; the SEEN pytest tail text (not relayed for this row) |
| E4 | Builder sha resolvability | `git cat-file -t 62a9f12197f2` fatal (exit 128) and `git cat-file -t 7a2bebd2b896...` fatal (exit 128), measured this run | M | both relayed shas are branch-side pre-squash identifiers, gone with the branch — normal lander shape, not a loss; the gate's prefix-match (`superleader/land_gate.py:139-143`) cannot be rechecked post-squash from this clone | equality of either branch head's bytes vs squash bytes |
| E5 | Landed squash | `9d0f56916d8ef9459b733f4c66a3181061f0dce2`, parent `ac9ac38a05b6`, tree read at HEAD freeze, author == committer = landing identity, both 2026-12-12T20:56:13-05:00 = 2026-12-13T01:56:13Z, 1 file +249 -0 (`studies/git50-wave240-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landed squash names this row id | the builder heads (lander-rewritten; both branch copies gone, E4) |
| E6 | LANDED note / done_at | squash `9d0f569`, at 2026-12-13T02:00:27Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 254 s | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `76a311cc23bbe99efa88ffacfd742e66712859c9` at `9d0f569` == blob at HEAD for the wave240 file; `git diff 9d0f569 HEAD` on that file = 0 lines; ancestor exit 0; `git log --all -- <path>` = 1 commit | M | the lander squashed exactly what the tree carried; nothing was lost after landing | equality against either builder head's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep=t_261213002302bc0f83` = 1 line, measured); this brief relays no FIX for git50; gate holds on FIX-after-READY (`superleader/land_gate.py:134-137`) | M + B | a bounded negative for a FIX round after READY | a hub FIX note with no git trace; any pre-READY retry round (E2) |
| E9 | Chain latencies | filing->READY 4053 s; READY->squash 1538 s; squash->done 254 s; READY->done 1792 s; filing->done 5845 s (1h37m25s); pre-READY share 69.3%, READY->squash share of READY->done 85.8% | B + D + M | every leg is a point value (READY/done relayed, filing decoded, squash measured, dates bracketed) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Payload CHECK re-run | wave240 file on blob `76a311cc`: brief CHECK `grep -cE` = **38** dated lines, exactly its own claim (`studies/git50-wave240-landing-1212.md:228-229`); freshness exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, reproducing its CHECK block (`:230-235`) | M + P | the deferred-count form survives a second-wave re-run for the third time running on this seat (wave227 49 -> wave240 38 -> here 38 reproduced) | that the payload's own suite number (5093 passed) still holds on today's HEAD — re-measure is E12's suite leg, below in CHECK |
| E11 | Two-sha discrepancy | brief sha `62a9f12197f2` (B, this row's allocation line) vs payload sha `7a2bebd2b896...` (P, `studies/git50-wave240-landing-1212.md:239`); payload also claims its first commit added "+247 lines" (`:240`) while the squash measured +249 (E5); payload states "A second commit on this row restates that sha" (`:242-243`) | B + P + M | the two-sha shape is consistent with a first commit plus a restating second commit on the builder branch; neither sha resolves (E4), so the consistency stays a hypothesis | which commit each sha names; whether the restating commit is `62a9f12197f2` |
| E12 | Refill leg (this fill20b row) | done 02:00:27Z -> probe 02:04:48Z (261 s, OPEN=0) -> probe 2026-12-13T02:07:27Z (420 s after done, OPEN=0) -> this row filed 2026-12-13T02:10:55Z (D, digits `261213021055`) = 628 s after done, 208 s after probe 2 | B + D | the fill20b wave was filed 208 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave249 allocated seats (20 seats, done order)

Tier B READY seconds and `done_at` from this brief's allocation lines; tier M squash
stamps read from this clone (`git log --all --grep=<row>`, converted from `-05:00` to
UTC); latencies are stdlib `datetime` arithmetic recomputed this run, never inherited.
These twenty are the allocated zeroed seats, not a claimed complete wave census (the
brief names READY1 git5 as still pending at last scan).

| Pos (done order) | Seat | READY (B) | Squash (M) | done (B) | Squash->done s | READY->done s |
|---|---|---|---|---|---:|---:|
| 1 | git29 | 01:28:55 | 01:55:24Z | 02:00:00 | 276 | 1865 |
| 2 | git40 | 01:28:58 | 01:55:27Z | 02:00:02 | 275 | 1864 |
| 3 | git32 | 01:29:39 | 01:55:46Z | 02:00:11 | 265 | 1832 |
| 4 | git47 | 01:29:54 | 01:55:50Z | 02:00:13 | 263 | 1819 |
| 5 | git41 | 01:30:09 | 01:55:54Z | 02:00:19 | 265 | 1810 |
| 6 | git43 | 01:30:19 | 01:55:58Z | 02:00:22 | 264 | 1803 |
| 7 | git50 | 01:30:35 | 01:56:13Z | 02:00:27 | 254 | 1792 |
| 8 | git39 | 01:30:53 | 01:56:30Z | 02:00:33 | 243 | 1780 |
| 9 | git31 | 01:30:57 | 01:56:34Z | 02:00:35 | 241 | 1778 |
| 10 | git36 | 01:30:57 | 01:56:49Z | 02:00:38 | 229 | 1781 |
| 11 | git45 | 01:31:07 | 01:57:06Z | 02:00:40 | 214 | 1773 |
| 12 | git46 | 01:31:07 | 01:57:11Z | 02:00:43 | 212 | 1776 |
| 13 | git34 | 01:31:30 | 01:57:16Z | 02:00:45 | 209 | 1755 |
| 14 | git37 | 01:31:53 | 01:57:21Z | 02:00:48 | 207 | 1735 |
| 15 | git48 | 01:32:24 | 01:57:24Z | 02:00:51 | 207 | 1707 |
| 16 | git38 | 01:32:36 | 01:57:28Z | 02:00:53 | 205 | 1697 |
| 17 | git44 | 01:39:39 | 01:57:32Z | 02:00:55 | 203 | 1276 |
| 18 | git6 | not relayed | 01:57:36Z | 02:00:58 | 202 | NIC |
| 19 | git7 | not relayed | 01:57:43Z | 02:01:00 | 197 | NIC |
| 20 | git3 | not relayed | 01:57:47Z | 02:01:02 | 195 | NIC |

Derived wave numbers (all stdlib, this run): squash span **143 s**
(01:55:24Z-01:57:47Z, all 20 measured), done span **62 s**
(02:00:00Z-02:01:02Z), span difference **-81 s** on the full cohort; squash order
equals done order at all 20 positions. Relayed READY seconds (17 of 20) span
**644 s** (01:28:55Z-01:39:39Z), a span difference of -582 s against the done span —
quoted with its mixed base (n=17 vs n=20) attached, never bare. READY order equals
done order on the relayed 17 (the two exact ties, git31/git36 at 01:30:57Z and
git45/git46 at 01:31:07Z, are both preserved in done order); latencies fall
1865 s -> 1697 s down the relayed seats with micro-bumps exactly at the ties
(+3 s git36, +3 s git46), then git44 drops to 1276 s because its READY second
(01:39:39Z, 423 s after git38's) is late while its squash sits in the same lander
sequence — a late READY, not a fast landing. git50's 1792 s is position 7 of 20 in
done order, position 7 of 20 in squash order, and position 7 of 17 in READY order.

## Findings

**F1 — READY->done is a point value here, and 85.8% of it sits before the squash.**
READY second (01:30:35Z, B), squash stamp (01:56:13Z, M) and done second
(02:00:27Z, B) are all on record, so READY->done = 1792 s = READY->squash 1538 s
(85.8%) + squash->done 254 s. Quoting only the 254 s squash->done lag as "the
landing wait" would understate the leg by 1538 s; quoting only the sum hides which
part a fleet change could move. Both sub-legs need their own stamp (E9).

**F2 — The lag fall is span arithmetic on the commit clock, full cohort this time.**
Squash seconds spread over 143 s collapse into a 62 s flip window (span difference
-81 s), so squash->done lags fall 276 s -> 195 s by construction, and squash order
equals done order at 20 of 20 positions. The READY clock tells the seat-shaped
half: relayed READY seconds spread over 644 s (n=17) collapse the same way, with
git44's 1276 s latency explained entirely by a READY second 423 s after its
neighbour's. git50's 254 s lag and 1792 s latency are positions in that arithmetic
(position 7 on all three clocks), not seat-speed readings.

**F3 — The largest leg is pre-READY, and its internal split is NIC.**
Filing->done is 5845 s; 4053 s (69.3%) elapsed before the SEEN+READY second. No
claim second or BURST note is relayed for git50, so that leg cannot be split into
claim/work/stall from evidence in this clone — naming it NIC (E2) instead of
inventing a pickup second is the finding. A report quoting only READY->done
(1792 s, 30.7%) hides where the row's life actually went; both legs need stamps.

**F4 — Two builder shas on record for one READY, neither resolvable: label the role.**
The brief relays sha `62a9f12197f2`; the landed payload's own READY stanza states
`7a2bebd2b896...` and says a second commit restates it
(`studies/git50-wave240-landing-1212.md:239-243`). Both are fatal on `cat-file`
here (E4), and the payload's "+247 lines" first-commit claim sits 2 lines short of
the measured +249 squash (E5/E11) — consistent with a restating second commit,
proven nowhere. The honest grade is NIC for both shas' bytes, with the landed
squash as the only resolvable identity. A relay that names which commit a sha
belongs to (first vs restating) would have closed this at zero cost.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence.**
Exactly one landed squash names this row (E8), the gate's newest-READY rule means
the landed READY is the 01:30:35Z one with SEEN fused before it and no FIX after
it in any relayed evidence (`superleader/land_gate.py:110-143`), and this brief
names no FIX for git50 (nor for any wave249 seat). The contrast form comes from an
earlier wave, where git23 needed a FIX round-1 and a 308 s FIX->re-READY leg
before landing (`studies/git35-wave241-landing-1212.md:186-191`) — here no such
leg is relayed for any seat, which is itself the bounded claim. "First-try" is
honest only in the bounded form: "1 landed squash, FIX rounds: none in evidence."

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the
rule make a leg a point value or a tight bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any latency comparison: wave249 is -81 s (62 s - 143 s, full 20-seat cohort on the measured commit clock), so lags fall 276 s -> 195 s by construction and git50's 254 s is position 7, not speed.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second and sha on every allocation line, labelled by commit role (first vs restating): this brief relays 17 of 20 READY seconds (git3/git6/git7 NIC) and a sha that disagrees with the payload's own restated sha (F4).** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp the pre-READY share and the READY->squash split beside READY->done (69.3% pre-READY; 1538 s + 254 s of 1792 s), and name the pre-READY split NIC until a claim second is relayed.** | 5 | 5 | 4 | 4 | **18** |
| 4 | **Re-run the landed payload's deferred CHECK count and freshness line on the next wave as a matter of form: 38 dated lines and `dated=23` reproduced exactly here (E10), third wave running on this seat.** | 4 | 5 | 5 | 4 | **18** |
| 5 | **Grade landing rows in the bounded form — landed squashes naming the row + "FIX rounds: none in evidence" — never bare "first-try".** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -81 s span difference
(62 s done span minus 143 s squash span, whole 20-seat cohort measured) before any
wave249 lag, because at -81 s the 276 s -> 195 s fall is arithmetic, squash order
equals done order at 20 of 20 positions, and git50's 254 s (position 7 on READY,
squash and done clocks alike) means nothing until that is said.** Rule 2 lands
next: it is what made this file's 1792 s a point value, and its absence is exactly
the three NIC rows (git3/git6/git7) plus the two-sha ambiguity in F4. Rule 3 keeps
the 69.3% pre-READY wait visible next to the landing headline. Rule 4 is cheap
hygiene this seat has now run three waves running. Rule 5 stops "first-try"
overstating a bounded negative.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill20b brief (row t_2612130210553c04f3, cycle249): 20 allocations with READY seconds (17 relayed), done seconds (git50 SEEN+READY 01:30:35Z sha `62a9f12197f2`, done 02:00:27Z), sweep window 02:00:00Z-02:01:02Z, probes 02:04:48Z/02:07:27Z OPEN=0, scoped landed >=1098 (cycle249) | 2026-12-13 | tool (60d) | E1-E3/E6/E8/E9/E12; wave table; F1-F3, F5 |
| S2 | git replay this session at HEAD `5134f49` (2026-12-13): git50 squash `9d0f56916d8e` (parent `ac9ac38a05b6`, author == committer 2026-12-12T20:56:13-05:00, 1 file +249), blob `76a311cc` == HEAD blob, 0-line diff, ancestor exit 0, 1 `--all --grep` hit for the row, both builder shas fatal (exit 128), 0 refs for the row id, all 20 cohort squash stamps | 2026-12-13 | tool (60d) | E4/E5/E7/E8; F1, F2, F4, F5; wave table |
| S3 | method: the audited row's own landed payload — `studies/git50-wave240-landing-1212.md` (squash `9d0f569`, 2026-12-13): READY sha `7a2bebd2b896...` at :239, "+247 lines" at :240, restatement note :242-243, deferred CHECK claim 38 at :228-229, filing decode :111, span-difference form reused here | 2026-12-13 | method (2y) | E1/E3/E10/E11; F2, F4, F5; form |
| S4 | method: this seat's predecessor payload — `studies/git50-wave227-landing-1212.md` (2026-12-12), the payload the wave240 row audited; deferred CHECK count 49 lineage for E10 | 2026-12-12 | method (2y) | chain form; E10 |
| S5 | method: nearest-wave predecessor — `studies/git35-wave247-landing-1212.md` (2026-12-12): 21-seat cohort form, span difference -137 s, bounded first-try grading, git23 FIX contrast via :186-191 of the wave241 payload it cites | 2026-12-12 | method (2y) | F2, F5; ranking criteria C1-C4 |
| S6 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` at :102-106, SEEN :537 / READY :538 writers | 2026-12-12 | tool (60d) | E2/E3; F5 |
| S7 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E4/E8; F4, F5 |
| S8 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` (2026-12-10) and `studies/ready-to-landed-wait-1210.md` (2026-12-10) | 2026-12-10 | method (2y) | F1 decomposition contrast |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds, `Study date:` reference pinning) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10; `tools/test_study_door.py` absent, measured this run) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated in-tree at `tests/test_fill23_claim_to_land_1210.py:145-153` (file date 2026-12-10) | 2026-12-10 | method (2y) | E1/E12; wave filing ages |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span and share above | 2026-12-13 | proven math | E9/E12; wave table |

Dated tally: S1-S10 = 10 dated sources (S11 proven math not counted toward the 5),
every tool source inside the 60-day threshold at the 2026-12-13 reference date; no
number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git50-wave249-landing-1212.md`
  -> **32** (>= 5, Done-when 1; measured this session on the restated committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git50-wave249-landing-1212.md`
  -> exit 0, `dated=23 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured
  this session; the pinned `Study date:` line above makes the reference deterministic).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in
  152.28s** (exit 0, measured this session by the checker sub-agent re-running the
  whole suite; this study adds one markdown file and changes no code, no test and
  no module).

## READY

READY: branch `burst/t_2612130210553c04f3`; sha `f65ee45b312ce4de850576595a3725e8a555c575`
— the commit that first added this file alone (one file +282 lines). CHECK output:
brief CHECK **32** >= 5 required; freshness exit 0 `dated=23` no STALE; full suite
**5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row
restates that sha with these measured outputs, per Done-when 3. The pre-existing
`opencode.json` harness edit present before this row's first edit is left uncommitted
and unstaged.

## FILES

- studies/git50-wave249-landing-1212.md (new; the only file this row adds).
