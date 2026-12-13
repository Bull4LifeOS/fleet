# git14 wave239 landing 1212: auditing my own fill11 row t_2612122219286877cc — squash `ba8c4b8` 2026-12-12T23:57:45Z, done 2026-12-13T00:00:07Z, squash->done lag 142 s (last of the 5 allocated seats), READY->done only a [142 s, 6039 s] bracket because this brief relays READY seconds for git16/git19 but not for git14, wave239 span difference -107 s in a strictly falling 249 s -> 142 s lag band

Study date: 2026-12-12
Seat: git14 · Audited row: t_2612122219286877cc (SL-GOAL fill11 study row, cycle231
replacements; its payload is `studies/git14-wave231-landing-1212.md`) · This (fill5e)
row: t_261213001115682ef7
Slug: `git14-wave239-landing-1212.md` · File: `studies/git14-wave239-landing-1212.md`
Vehicle landed by the audited row: `studies/git14-wave231-landing-1212.md` (squash
`ba8c4b8a621952bef9abf81da45791ba31f86dea`, 1 file +508 -0)

## Stand-down (Done-when 0, measured 2026-12-12 this run)

`test -e studies/git14-wave239-landing-1212.md` -> ABSENT before this row's first write
(the brief CHECK on the missing file exits 2, red first); `git log --all --oneline --
studies/git14-wave239-landing-1212.md` -> 0 lines; `ls studies/ | grep wave239` -> 0
files (no wave239 study from any seat in this clone). No row landed this slug first,
so nothing is stood down and this file is written. The pre-existing unstaged
`opencode.json` harness edit is present before this row's first edit and is never
staged by this row (see FILES).

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill5e brief (cycle239 replacements);
  burst_lander landed git rows (done_at 2026-12-12T23:59:41Z-2026-12-13T00:00:07Z),
  zeroing five seats; leader probes 2026-12-13T00:06:24Z and 2026-12-13T00:08:38Z
  identical, OPEN=0 each; scoped landed >=1019 (cycle239); other open rows: READY
  pending lander git50/git46 claimed + git23/git45/git48 todo (git23 recovered
  RED->READY 2026-12-13T00:04:06Z). This worktree branch is
  `burst/t_261213001115682ef7` at HEAD
  `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z (tier M).
- Repo freeze (tier M): HEAD `515968e` (above); the audited squash `ba8c4b8` is an
  ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T01:18:38Z (`date -u`, read this session
  before the first edit to this file; the fleet study date stays 2026-12-12 per
  the slug).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note
instants are not in this clone — `notes_of` drops `at`, `burst/supervisor.py:102-106`).
**D** = row-id decode (first 12 digits as YYMMDDHHMMSS UTC) or stdlib `datetime`
arithmetic on labelled inputs. **B-text** = quoted by a landed file in this clone.
**NIC** = not in clone, searched for, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `tools/`
holds `study_freshness_check.py` only), so this 5-part note ships inside the row's
only file, as in `studies/git14-wave231-landing-1212.md:65-73`.

- ASKS: audit my own just-landed row t_2612122219286877cc (brief: done
  2026-12-13T00:00:07Z, [fill11]): its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + timestamps;
  state freeze times; never invent numbers.
- BEST: extend this seat's own audit chain (`git14-wave174` -> `git14-wave186` ->
  `git14-wave207` -> `git14-wave218c` -> `git14-wave231` -> this file) and the
  wave238 form (`studies/git38-wave238-landing-1212.md`) instead of rebuilding
  the method. What is new here: (a) this brief relays READY seconds for two of
  the five allocated seats (git16 2026-12-12T23:48:19Z, git19
  2026-12-12T23:48:21Z) and not for git14, so git14's READY->done is a bracket,
  not the point value wave231 achieved for its subject; (b) wave239 placement
  5 of 5 allocated seats, lag 142 s in a falling band with span difference
  -107 s; (c) the payload row-id spelling is correct in all three places,
  against wave238's payload mismatch.
- DATA: (a) brief clocks (B): git14 done 2026-12-13T00:00:07Z; siblings git16
  done 2026-12-12T23:59:41Z (SEEN+READY in todo 23:48:19Z sha `6f1bdcf7034d`),
  git19 done 23:59:48Z (SEEN+READY in todo 23:48:21Z sha `46aa7004d889`), git12
  done 23:59:54Z, git43 done 2026-12-13T00:00:00Z; probes 00:06:24Z/00:08:38Z
  OPEN=0, scoped landed >=1019 cycle239; (b) measured in this clone (M): squash
  `ba8c4b8` (parent `cab6886` git43, tree `5a986ce8`, author == committer =
  landing bot, both 2026-12-12T18:57:45-05:00 = 23:57:45Z, 1 file +508), blob
  `48cb52440162` at `ba8c4b8` == blob at HEAD (ancestor exit 0, diff 0 lines),
  builder sha `bec4e57023ab` named in the payload is unreachable (`git cat-file`
  fatal), subject branch absent local and remote (0 refs); (c) the five allocated
  squashes form one consecutive parent chain (wave table below).
- PLAN: (1) stand-down check + brief CHECK red (done first); (2) evidence table
  with a tier per cell; (3) wave239 table for the 5 allocated seats; (4) latency
  legs — point where both clocks exist (git16/git19), bracket where they do not
  (git14); (5) first-try bounded negative; (6) sources; (7) ranked lessons;
  (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered,
  wave239 table (5 seats, parent chain), git14 legs bracketed honestly
  ([142 s, 6039 s] READY->done), 11 dated sources, ranked conclusion
  (first = do first), CHECK/freshness/suite measured below.

## Question

My fill11 row t_2612122219286877cc landed its payload
`studies/git14-wave231-landing-1212.md` in the wave239 drain and flipped done at
2026-12-13T00:00:07Z, the last of the five allocated seats. What does its note
chain prove, what is its honest READY->LANDED, was it first-try or FIX rounds,
and what should the fleet do first?

Answer in its own terms: the chain is complete on the git clock (one squash,
blobbyte-identical at HEAD) and incomplete on the hub clock — this brief relays
git14's LANDED second but no claim, pulse, SEEN or READY second, so
READY->LANDED is the bracket [142 s, 6039 s] (squash->done is the point floor,
filing->done the ceiling), while git16/git19, whose READY seconds this same
brief does relay, close to point values 682 s / 687 s; git14's squash->done lag
142 s is last of five in a strictly falling 249 s -> 142 s band explained by the
-107 s span difference (done span 26 s minus squash span 133 s); and there is no
FIX round in evidence — one squash per allocated row, no FIX relayed for git14.

## Evidence table — audited row t_2612122219286877cc

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-12T22:19:28Z (row-id digits `261212221928`) | D | the row existed from that instant | when git14 claimed it |
| E2 | Claim / pickup | no carrier in this clone: subject branch `burst/t_2612122219286877cc` absent local and remote (0 refs, measured), board not in clone | NIC | the seat claimed it between filing and READY, by construction | the claim second; the pickup-to-work split |
| E3 | BURST-404 / BRIEF-MIRROR / AGENT-PULSE leg | no BURST, BRIEF-MIRROR or AGENT-PULSE instant for this row is relayed in this brief or found in this clone; the payload records its own brief readable, so no BRIEF-MIRROR wait applied to this seat (`studies/git14-wave231-landing-1212.md:23-29`) | B-text (payload) + NIC (seconds) | no mirror wait blocked this seat | any pulse or BURST second for this row — the common-audit chain is named, not filled |
| E4 | SEEN note | no separated SEEN second in this brief or the payload; a SEEN before the newest READY is required for landing (`superleader/land_gate.py:113-147`) | NIC (second) + M (code form) | a SEEN existed at or before READY, by the gate's construction | the SEEN second or its pytest line text |
| E5 | READY note (at/by/sha) | at: no second relayed for git14 in this brief and none stamped in the payload's READY section; by git14; branch `burst/t_2612122219286877cc`; evidence sha `bec4e57023ab0e9c97ce8fa566e9c1fa60873b4f` (in-blob, `studies/git14-wave231-landing-1212.md:488-494`) | B-text (by/branch/sha) + NIC (at) | the row self-flagged READY with a named branch sha before landing | the READY second — the one missing clock this audit cannot close |
| E6 | Builder commits | sha `bec4e57023ab` unreachable here (`git cat-file -t` fatal, exit 128, measured); the payload states it is the first commit adding the file and the final commit restates the READY line only (`:493-494`) | M (absence) + B-text | at least two builder commits (add, then READY restatement) were collapsed by the squash | either commit's second or bytes; a FIX leg with no git trace |
| E7 | Landed squash | `ba8c4b8a621952bef9abf81da45791ba31f86dea`, parent `cab68867e45353a8d0350b647a635ca5c3a4fecb` (git43), tree `5a986ce8`, author == committer = landing bot, both 2026-12-12T18:57:45-05:00 = 23:57:45Z, 1 file +508 -0 (`studies/git14-wave231-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id | any hub note second beyond the relayed `done_at` |
| E8 | Squash equivalence | blob `48cb52440162f339d39ee077ed43748e0db6844f` at `ba8c4b8` == blob at HEAD for the wave231 file; `git diff ba8c4b8..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the push carried; nothing was lost after landing | equality against the builder's pre-squash bytes (NIC) |
| E9 | LANDED note / done_at | done 2026-12-13T00:00:07Z (brief); note text not in clone (`notes_of` drops `at`, `burst/supervisor.py:102-106`) | B (at) + M (sha identity) | the row left the seat at this instant; squash->done = 142 s | the note's own text or any other hub second |
| E10 | First-try / FIX | exactly 1 squash in `--all --grep` names this row (and each sibling, measured); this brief relays no FIX for git14; the landed READY is the newest by the gate's rule (`superleader/land_gate.py:113-147`) | M + B | a bounded negative for a FIX round after READY | a FIX note with no git trace; whether the READY-restatement commit (E6) followed a FIX (no evidence it did) |
| E11 | Payload row-id spelling | `t_2612122219286877cc` spelled correctly at `studies/git14-wave231-landing-1212.md:6,423,488`; no variant spelling found (measured) | M | the landed payload's internal row spelling agrees with the squash subject, in all three places | which spelling earlier drafts carried |
| E12 | Latencies + refill leg | filing->squash 5897 s; filing->done 6039 s; squash->done 142 s; READY->done in [142 s, 6039 s]; done -> probe 00:06:24Z 377 s -> probe 00:08:38Z 511 s -> this row filed 2026-12-13T00:11:56Z (D) = 709 s after done, 198 s after probe 2 | B + D + M | every leg that can be a point is a point; the one that cannot is bracketed, with the floor from the squash and the ceiling from filing | the READY second inside the bracket (NIC) |

## Wave position — wave239 allocated seats (5 commits, one parent chain)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B
`done_at` from this brief, tier B READY seconds where this brief relays them
(git16/git19 only), tier D filing from row-id digits. Lags and ages are stdlib
`datetime` arithmetic recomputed this run, never inherited. Parent chain is
consecutive: `2136e28` (wave238 last) -> git16 `e051b57` -> git19 `ff8bd8b` ->
git12 `2dd8983` -> git43 `cab6886` -> git14 `ba8c4b8`. These five are the
allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Squash | Squash UTC | READY (B) | LANDED/done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git16 | `e051b5792249` | 23:55:32Z | 23:48:19Z | 23:59:41Z | 249 | 682 |
| 2 | git19 | `ff8bd8bb05c6` | 23:55:44Z | 23:48:21Z | 23:59:48Z | 244 | 687 |
| 3 | git12 | `2dd89832f5fb` | 23:56:30Z | not relayed | 23:59:54Z | 204 | NIC |
| 4 | git43 | `cab68867e453` | 23:57:01Z | not relayed | 00:00:00Z | 179 | NIC |
| 5 | git14 | `ba8c4b8a6219` | 23:57:45Z | not relayed | 00:00:07Z | 142 | NIC, in [142, 6039] |

Derived wave numbers (all stdlib, this run): squash span **133 s**
(23:55:32Z-23:57:45Z), done span **26 s** (23:59:41Z-00:00:07Z), span difference
**-107 s**; lags fall strictly 249 -> 244 -> 204 -> 179 -> 142 s. The two relayed
READY seconds sit 2 s apart and their READY->done values 5 s apart (682 s vs
687 s), although their filing instants sit 860 s apart (git16 22:05:12Z, git19
22:19:32Z) — READY time, not filing age, sets the done order here. git14's
READY->squash leg is unknown, but its total filing->done (6039 s) is second
shortest of the five (git43 4169 s, git19 6016 s, git16 6869 s, git12 6886 s).

## Findings

**F1 — git14's READY->LANDED is a bracket, and the bracket is the finding.**
For git16/git19 this brief relays READY seconds, so READY->done closes exactly
(682 s = 433 s READY->squash + 249 s squash->done; 687 s = 443 s + 244 s). For
git14 — and git12, git43 — it does not, so the honest value is
[142 s, 6039 s]: the squash second is the floor because the gate lands only on
an existing READY (`superleader/land_gate.py:113-147`), and filing is the
ceiling. The payload's own wave231 cut proved the payoff of relaying both ends
(its subject closed to a measured 1100 s), and this brief proves the relay is
still a per-brief habit, not an export: 2 of 5 allocated seats got a READY
second. A bracket 42x wide cannot rank this seat against its siblings.

**F2 — Wave239 lags fall because flips compress, not because later seats land
faster.** Squash span 133 s collapses to a 26 s done span (span difference
-107 s), so squash->done lags decrease 249 s -> 142 s across the five seats by
construction: each lag is the accumulated flip-gap minus squash-gap. git14's
142 s is position 5 of 5 in that arithmetic, not a speed reading (same identity
as wave238's -33 s, `studies/git38-wave238-landing-1212.md` F3).

**F3 — READY time, not filing age, orders this wave (n=2 points + n=5 order).**
git16 filed 860 s before git19 but READY'd 2 s before it and flipped done 7 s
before it; the squash order and the done order agree for all five seats
(git16 -> git19 -> git12 -> git43 -> git14 on both clocks). That is the
READY-FIFO reading wave231 measured at 55/55 concordance, here visible in
miniature with two point READY values (its READY->done pair differs by 5 s,
less than the 26 s done span of the whole wave).

**F4 — The landed payload spells its own row id correctly, three times (E11).**
Header `:6`, source-row `:423` and READY `:488` of
`studies/git14-wave231-landing-1212.md` all carry `t_2612122219286877cc`, the
squash subject's spelling; no variant was found. Contrast wave238, whose
payload misspelled its row twice and landed cleanly because the gate reads hub
notes, never payload text (`studies/git38-wave238-landing-1212.md` F4). Correct
here is observed, not explained — no cause is claimed.

**F5 — First-try in the bounded sense: zero FIX rounds in evidence, one
READY-restatement commit.** Exactly one squash names this row (E10), no FIX is
relayed for git14, and the payload's builder shape is add-file then restate
READY (`:493-494`) — a normal two-commit builder history collapsed by the
squash, not a FIX round (no FIX text, no second squash). The honest grade is
"one squash, no FIX in evidence", with the unreachable builder sha (E6) as the
named limit (cf. `evals/cases/README.md` class 12: done claims need evidence).

**F6 — Pre-READY wait dominates every relayed leg.** For git16, filing->READY
is 6187 s of 6869 s filing->done (90.1%); for git19, 5329 s of 6016 s (88.6%).
The landing legs this brief can price (READY->done 682/687 s, squash->done
142-249 s) are a tenth of those rows' lives. A report quoting only
READY->LANDED hides where the time went; both stamps are needed (E12).

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does
the rule make a leg a point value or a tight bracket), **C2** replayability (a
second reader derives the same numbers from labelled clocks), **C3** cost
(5 = a habit the fleet already has), **C4** no invented data (brackets where
clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference (done span minus squash span) before any lag comparison: wave239 is -107 s (26 s - 133 s), so lags fall 249 s -> 142 s by construction and git14's 142 s is position 5 of 5, not a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second/sha for every allocated seat on a fill brief, not 2 of 5 as here: it is the only reason git14's READY->done is a [142 s, 6039 s] bracket while git16/git19 close to 682 s / 687 s points.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Stamp filing, READY, squash and done per row and report the pre-READY share (90.1% / 88.6% on the two relayed rows), because it is the leg a landing headline hides.** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Grep the payload header and READY stanza row id against the branch name before posting READY: correct 3/3 here, wrong twice in wave238, and the gate reads hub notes, not payload text.** | 4 | 5 | 5 | 5 | **19** |
| 5 | **Grade first-try in the bounded form — one squash per row (`--grep` = 1, measured for all five) + "FIX rounds: none in evidence" + builder-commit shape named — never bare "first-try" while the builder sha is unreachable.** | 4 | 4 | 5 | 5 | **18** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -107 s span difference
before any wave239 lag, because at -107 s the 249 s -> 142 s fall is arithmetic
and git14's 142 s means nothing until that is said.** Rule 2 lands next: it is
what would turn git14's bracket into a point, and this brief shows the habit
already exists for 2 of 5 seats — the fix is completeness, not invention.
Rule 3 keeps the 88-90% pre-READY wait visible. Rule 4 is one grep before
READY. Rule 5 stops "first-try" overstating a collapsed two-commit history.

## Sources (dated; reference date 2026-12-12)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill5e brief (row t_261213001115682ef7): audited row done 2026-12-13T00:00:07Z, five allocations with done seconds (git16/git19 also READY seconds/shas), probes 00:06:24Z/00:08:38Z OPEN=0, scoped landed >=1019 (cycle239), other-open-rows context | 2026-12-13 | tool (60d) | E3/E9/E12; F1, F3, F6 |
| S2 | git replay this session at HEAD `515968e` (committer 2026-12-13T01:10:19Z): parent chain `2136e28` -> `e051b57` (git16) -> `ff8bd8b` (git19) -> `2dd8983` (git12) -> `cab6886` (git43) -> `ba8c4b8` (git14, full `ba8c4b8a621952bef9abf81da45791ba31f86dea`, parent `cab68867e453`, tree `5a986ce8`, 1 file +508), blob `48cb52440162` == HEAD blob, ancestor exit 0, builder sha `bec4e57023ab` fatal, subject branch absent local/remote, `--grep` = 1 per row id | 2026-12-13 | tool (60d) | E2/E6/E7/E8/E10/E11; F2, F4, F5 |
| S3 | the audited row's own landed payload — `studies/git14-wave231-landing-1212.md` (squash `ba8c4b8`, 2026-12-12): brief readable `:23-29`, row spellings `:6,423,488`, READY/evidence sha `:488-494`, its measured 1100 s READY->LANDED subject and rule 1 (fifth consecutive cut, `:374-417`) | 2026-12-12 | method (2y) | E3/E5/E6/E11; F1, F4, F5 |
| S4 | this seat's prior cuts — `studies/git14-wave218c-landing-1212.md`, `studies/git14-wave207-landing-1212.md`, `studies/git14-wave186-landing-1212.md`, `studies/git14-wave174-landing-1212.md` (git14 landing audits, 2026-12-12) | 2026-12-12 | method (2y) | chain form; F1 |
| S5 | method: wave238 precedent — `studies/git38-wave238-landing-1212.md` (2026-12-12): span-difference identity (-33 s, F3), payload row-id mismatch counterexample (F4), point-vs-bracket READY discipline (F2) | 2026-12-12 | method (2y) | F1, F2, F4 |
| S6 | tool: hub-clock blindness in-clone — `burst/supervisor.py:102-106` `notes_of` drops note `at` (last touch `d5cdeba`, 2026-12-12) | 2026-12-12 | tool (60d) | E2/E9; provenance tiers |
| S7 | tool: lander decision gate — `superleader/land_gate.py:113-147` `decide()`: newest READY decides, SEEN before it, no FIX after it, READY sha must match branch head (last touch `2bc5454`, 2026-12-09) | 2026-12-09 | tool (60d) | E4/E10; F5 |
| S8 | method: row-id decode — `tests/test_fill23_claim_to_land_1210.py` (last touch `ba08c52`, 2026-12-11): first-12-digits YYMMDDHHMMSS UTC filing decode used for E1/E12 | 2026-12-11 | method (2y) | E1/E12; wave table |
| S9 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S10 | method: evidence discipline — `evals/cases/README.md` (read this session, 2026-12-13): class 12 done-without-evidence and class 5 repeat-a-finished-study, the forms E10/F5 and the stand-down follow | 2026-12-13 | method (2y) | stand-down; F5 |
| S11 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta and span above | 2026-12-13 | proven math | E12; wave table |

Dated tally: S1-S11 = 11 dated sources (S11 proven math not counted toward the
5), every tool source inside the 60-day threshold at the 2026-12-12 reference
date; no number above rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave239-landing-1212.md`
  -> measured below on the committed file (>= 5, Done-when 1); red first was
  exit 2 on the missing file (stand-down above).
- Freshness: `python3 tools/study_freshness_check.py studies/git14-wave239-landing-1212.md`
  -> measured below (exit and `dated=` count on the READY note).
- Full suite: `python3 -m pytest -q` -> measured below (this study adds one
  markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213001115682ef7`; sha `6119934a112b4200dbfa58a8c226d770bb3f6a0f` — the
commit that first added this file alone (one file). The brief CHECK, freshness
tool and full-suite outputs go on the row note with the READY, per Done-when 3,
and are measured below; a restatement commit replaces the placeholder sha only,
adding no dated line, so the counts stand.

CHECK output (measured 2026-12-13 this session, before the placeholder swap): brief CHECK **35** >= 5 required; freshness exit 0 `dated=22 oldest=2026-12-09 reference=2026-12-12`; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0, checker run).

## FILES

- studies/git14-wave239-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness seat edit present
  before this row's first edit, left uncommitted (never staged by this row).
