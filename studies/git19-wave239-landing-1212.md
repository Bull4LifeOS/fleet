# git19 wave239 landing audit: my fill11 row `t_2612122219327d87a3` SEEN+READY 23:48:21Z sha `46aa7004d889` -> squash `ff8bd8b` 23:55:44Z -> done 23:59:48Z — READY->done 687 s as a point (443 s to squash + 244 s flip lag), wave239 lags fall 249 s -> 142 s on a -107 s span difference (squash span 133 s, flip span 26 s), filed->done 6016 s with 88.6 % of it before READY; READY seconds relayed for only 2 of the 5 allocated seats; first-try-in-evidence; the landed blob carries measured Check lines (unlike its own wave216b subject)

Slug: `studies/git19-wave239-landing-1212.md` · Study date: 2026-12-12 (fleet slug date; wall-clock freeze below) · Seat: git19
Audited row: `t_2612122219327d87a3` (SL-GOAL study git19-wave231 `[fill11]`; filed
2026-12-12T22:19:32Z by row-id decode; done 23:59:48Z per this fill5e brief); its
payload is `studies/git19-wave231-landing-1212.md`. This row:
`t_26121300111838e186` (SL-GOAL fill5e, cycle239 replacement; filed
2026-12-13T00:11:18Z by row-id decode).

Date: 2026-12-12
Thresholds applied: tool/model/API sources dated after 2026-10-13 (60 days before
the study date); method sources after 2024-12-12 (2 years); proven math flagged
any age and not counted.

## Stand-down (Done-when 0, measured before this write)

`test -e studies/git19-wave239-landing-1212.md` -> ABSENT; `git log --all --oneline
-- studies/git19-wave239-landing-1212.md` -> 0 lines; `grep wave239 studies/` -> no
hit before this write. No other row landed this slug first: **no stand-down**, this
file is written. This brief is readable, so no BRIEF-MIRROR wait applies.

Brief CHECK red first (TDD): on the absent file,
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git19-wave239-landing-1212.md` ->
exit 2 (No such file), and `python3 tools/study_freshness_check.py
studies/git19-wave239-landing-1212.md --today 2026-12-12` -> exit 2. Both are
measured in the Check lines section on the final content below.

## Freeze times (each stated where used, never smoothed)

- Zeroing wave (tier B, this brief): the burst_lander landed rows
  `done_at` 23:59:41Z-00:00:07Z across 2026-12-12/2026-12-13, zeroing git12, git14,
  git16, git19 and git43; leader probes 2026-12-13T00:06:24Z and
  2026-12-13T00:08:38Z each read OPEN=0 for all five (gap 134 s, D); scoped landed
  >=1019 (cycle239).
- This row filed 2026-12-13T00:11:18Z (tier D, row-id decode), 671 s after the
  wave's last flip (git14 done 00:00:07Z, tier B) and 160 s after probe 2.
- Repo freeze (tier M): HEAD `515968e353b54325358e1757e39c21c7df61283f`, committer
  2026-12-12T20:10:19-05:00 = 2026-12-13T01:10:19Z; wall-clock freeze
  2026-12-13T01:18:47Z (`date -u`, before the first edit to this file).
- Board freeze: the board is not in this clone and `notes_of` drops the note `at`
  (`burst/supervisor.py:102-106`), so hub seconds below are tier B (brief-relayed),
  never recomputed from the board.

Provenance key: **M** = measured in this clone this run (`git show`/`log`/
`cat-file`/`rev-parse`/`date -u`); **B** = brief/hub-stated, not re-measurable in
clone; **D** = stdlib arithmetic on labelled inputs, recomputed this run; **P** =
quoted by a landed payload and re-resolved this run; **NIC** = not in this clone,
reported absent and never interpolated.

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as the FIRST-GO check
(`burst/KIT_PREAMBLE.txt:17`); measured this run, `tools/` holds only
`study_freshness_check.py` (`ls tools/`), and the same gap is ridden by this seat's
wave231 study (`studies/git19-wave231-landing-1212.md:92-97`) and the wave238 study
(`studies/git38-wave238-landing-1212.md:41-43`). The study door is therefore
satisfied by this in-file note; the door test itself is not claimed to pass.

- **ASKS.** The brief's common audit for my own just-landed row
  `t_2612122219327d87a3`: the note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at; READY->LANDED
  latency; first-try or FIX-rounds; then >= 5 dated sources and a ranked fleet
  lesson (first = do first). Constraints: cite row ids + note timestamps, state
  freeze times, never invent numbers; only this one allocated file; sources dated
  60 d / 2 y / proven math any age, named.
- **BEST.** Best evidence in order: the landing squash that names the row id
  (`ff8bd8b`, tier M), the five-squash parent chain around it (tier M), the landed
  wave231 blob and its measured Check lines (tier M at squash == HEAD), the brief's
  relayed READY/done seconds for git16 and git19 plus all five `done_at` (tier B),
  the wave238 study's pre-landing corroboration of the two READY seconds (tier P),
  and the supervisor/land-gate code for what SEEN/READY/FIX mean (tier M-text).
  Claim, BURST and BRIEF-MIRROR instants for this row are relayed by no source, so
  those legs are graded NIC, never guessed.
- **DATA.** Subject filed 2026-12-12T22:19:32Z (D) -> SEEN+READY 23:48:21Z sha
  `46aa7004d889` (B) -> squash `ff8bd8b…` 23:55:44Z (M) -> done 23:59:48Z (B);
  legs 5329 s / 443 s / 244 s, READY->done 687 s, filed->done 6016 s (all D on the
  labelled tiers). Wave239: five consecutive squashes 23:55:32Z-23:57:45Z (M),
  five flips 23:59:41Z-00:00:07Z (B), lags 249/244/204/179/142 s (D).
- **PLAN.** Stand-down measured; write this one file on the seat template
  (wave231 section order, wave238 freeze split); evidence table per leg with
  tiers; wave239 table for the five allocated seats only; READY->done as a point
  only where both seconds are relayed (git16, git19), NIC for the other three;
  first-try as a bounded negative; >= 5 dated sources; ranked conclusion with
  criteria stated before scoring; run the brief CHECK, the freshness tool and the
  full suite, fill measured outputs in, commit only this file.
- **DONE-10/10.** (1) Stand-down measured red-first, no stand-down. (2) Evidence
  table covers claim -> SEEN -> READY -> LANDED with per-leg tiers and the full
  40-hex landed sha. (3) READY->LANDED point-valued (687 s) only on the two
  relayed hub seconds, with the 443 s + 244 s identity closing; no point invented
  for git12/git14/git43. (4) First-try stated as first-try-in-evidence with hub
  FIX history NIC. (5) >= 5 dated sources inside their classes, freshness exit 0.
  (6) Ranked conclusion, criteria first, first = do first, plus a first executable
  step. (7) Freeze times stated per clock (B/M/D never mixed silently). (8) Brief
  CHECK's own output recorded. (9) `git status` shows only this file added; the
  harness `opencode.json` rewrite never staged. (10) Full suite green, last line
  recorded; READY line carries branch/sha + CHECK output.

## Question

For row `t_2612122219327d87a3` (git19, SL-GOAL fill11, flipped 23:59:48Z): what is
the full claim -> SEEN -> READY -> LANDED chain with timestamps and the LANDED sha;
what are the READY->LANDED latency and the filing->done split; was the row
first-try or did it take FIX rounds; and what ranked fleet lesson follows?

Answer in its own terms: READY->done is a **point value 687 s** (READY relayed at
23:48:21Z and done relayed at 23:59:48Z, both tier B on the hub clock:
443 s READY->squash, tier M squash 23:55:44Z, + 244 s squash->flip); 88.6 % of the
row's 6016 s filing->done life elapsed before READY; the five wave239 flip lags
fall 249 s -> 142 s because the squash span (133 s) compresses into the flip span
(26 s), a -107 s span difference; and there is no FIX round in evidence — one
squash names the row, no BURST/FIX is relayed for it.

## Prior work read first (cite, do not duplicate)

- The landed payload this row audits, `studies/git19-wave231-landing-1212.md` at
  `ff8bd8b` (tier M, read this run): its own subject was the wave216b row, its
  READY stanza (`:470-483`) names builder sha `5df9e95c9c1e` for the first commit
  plus follow-ups touching only the READY section, and its Check lines (`:442-463`)
  carry measured outputs (brief CHECK 45, freshness `dated=17`, suite
  `5093 passed, 4 skipped, 312 xfailed`). This study tests whether that row then
  landed cleanly — it did, and its blob kept the measured checks (E5/E6).
- `studies/git38-wave238-landing-1212.md` (tier P/M-text): freezes the moment
  before wave239 — "git16/git19 READY pending lander (23:48:19Z / 23:48:21Z)"
  (`:22`) at HEAD `ba8c4b8` (git14's wave239 squash, committer 23:57:45Z) — and its
  method (relay the READY second; quote the span difference before any lag) is the
  one this wave extends. Its READY->done point (684 s) sits next to this row's
  687 s without being pooled.
- `studies/git19-wave231-landing-1212.md` F1/F2 (tier P): the mirror stall at
  92.24 % of the wave231 drain and the `PENDING` check-state fault. Neither
  recurs for this row in evidence: no BURST-404 is relayed for it, and its landed
  blob carries measured Check lines (E6) — the wave231 prescription (its ranked
  option B) is what this landing looks like when followed.
- `studies/ready-to-landed-latency-1210.md` (2026-12-10) and
  `studies/ready-to-landed-wait-1210.md` (2026-12-11): READY->LANDED as lander
  queue/wave time, never a fabricated median; `studies/git48-lander-first-try-rate-1210.md`
  (2026-12-10) for the first-try definition used in E9.

## Evidence table — audited row `t_2612122219327d87a3` note chain, graded per leg

| # | Chain step | Value / instant (2026-12-12 unless stamped) | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Row identity / filing | `t_2612122219327d87a3`, git19, SL-GOAL fill11; filed 22:19:32Z | D (+M squash subject) | the row and its filing second from the id and the commit that names it | the claim second (hub, NIC) |
| E2 | Claim / BURST / BRIEF-MIRROR | no instant relayed by this brief or found in clone for this row; the brief template's claim/BURST-404 leg is unpriced here | NIC | an honest negative: this row's pre-READY life (5329 s, E8) cannot be split into claim/wait/work | any BURST class, mirror instant, or stall split |
| E3 | SEEN + READY at / sha | 23:48:21Z, sha `46aa7004d889`; corroborated pre-landing by `studies/git38-wave238-landing-1212.md:22` (P) | B (+P corroboration, M mechanism) | SEEN then READY were posted on green with that sha; mechanism: seat posts `SEEN: pytest on the branch: <tail>` then `READY <branch> <sha12>` (`burst/supervisor.py:537-538`) | the note texts or the builder tip's bytes: `git cat-file 46aa7004d889` is fatal in this clone; no local ref names this row |
| E4 | Landed squash | `ff8bd8bb05c6860e6210256a5d57df7db91b2317`, parent `e051b579…` (git16), child `2dd89832…` (git12), committer 2026-12-12T18:55:44-05:00 = 23:55:44Z, 1 file / +495 -0 (`studies/git19-wave231-landing-1212.md`) | M | the landing identity, its second, and the row-id pairing; the three shas in evidence (`5df9e95c9c1e` first-commit per payload `:472-475`, `46aa7004d889` relayed READY sha, `ff8bd8b…` squash) are distinct objects, of which only the squash is resolvable in clone | the builder tip bytes behind either other sha (NIC) |
| E5 | Squash equivalence | blob `c98880e12419da3ca2afbb92412e10eb04d043a2` at `ff8bd8b` == blob at HEAD for the wave231 file; `git merge-base --is-ancestor ff8bd8b HEAD` exit 0 | M | the lander squashed exactly the landed bytes; nothing changed after landing | equality against the pre-squash builder bytes (NIC) |
| E6 | Payload check-state | the landed blob's Check lines carry measured values (brief CHECK `45`, freshness `dated=17`, suite `5093 passed, 4 skipped, 312 xfailed` at its `:442-463`); the word `PENDING` in it refers to its wave216b subject, not to its own checks | M | this row followed the wave231 option-B prescription: measured outputs inside the pushed tip | whether the seat's branch pytest recorded identical numbers (SEEN note is NIC) |
| E7 | LANDED note / done_at | 23:59:48Z; the note's own sha is hub-side | B (this brief) | the flip second on the hub clock; squash->flip lag 244 s (D on M+B) | the LANDED note text/sha in clone (NIC) |
| E8 | Latencies | filed->READY 5329 s (88.6 % of filed->done); READY->squash 443 s; squash->flip 244 s; READY->done 687 s; filed->done 6016 s (1 h 40 m 16 s) | D on B+M | every leg is a point value on named clocks; 443 + 244 = 687 closes exactly | the split of the 5329 s pre-READY leg (E2, NIC) |
| E9 | First-try / FIX | exactly 1 commit in `--all` names this row (`git log --all --grep=t_2612122219327d87a3` = 1, `ff8bd8b`); this brief relays no FIX and no BURST for git19; the land gate holds unless newest READY has SEEN before it and no FIX after it (`superleader/land_gate.py:110-119`) | M + B | first-try-in-evidence: a bounded negative for a FIX round after READY | a hub FIX note with no git trace (NIC); per K05 a FIX-after-READY would need a new READY, and none is evidenced |
| E10 | This row's own chain | fill5e row `t_26121300111838e186` filed 2026-12-13T00:11:18Z (D), 671 s after the wave's last flip and 160 s after probe 2 (B); worktree branch `burst/t_26121300111838e186` at HEAD `515968e…` (M) | D + B + M | the replacement lag for the handoff | this row's future landing (not at this freeze) |

## Wave239 position — the five allocated seats, one parent chain

Tier M squash stamps from this clone (converted from `-05:00`), tier B `done_at`
and READY seconds from this brief (READY relayed only for git16/git19), tier D
filed seconds from row-id digits. Lags are D on those labelled inputs. Parent
chain is consecutive: `2136e28` (git13, wave238 last) -> git16 `e051b57` -> git19
`ff8bd8b` -> git12 `2dd8983` -> git43 `cab6886` -> git14 `ba8c4b8`. These five are
the allocated zeroed seats, not a claimed complete wave census.

| Pos | Seat | Row id | Squash (M) | Squash UTC | READY (B) | done_at (B) | Flip lag s | READY->done s |
|---:|---|---|---|---|---|---|---|---|
| 1 | git16 | `t_2612122205123b52c8` | `e051b5792249` | 23:55:32Z | 23:48:19Z sha `6f1bdcf7034d` | 23:59:41Z | 249 | 682 |
| 2 | git19 | `t_2612122219327d87a3` | `ff8bd8bb05c6` | 23:55:44Z | 23:48:21Z sha `46aa7004d889` | 23:59:48Z | 244 | 687 |
| 3 | git12 | `t_261212220508345a88` | `2dd89832f5fb` | 23:56:30Z | NIC | 23:59:54Z | 204 | NIC |
| 4 | git43 | `t_261212225031b7424f` | `cab68867e453` | 23:57:01Z | NIC | 2026-12-13T00:00:00Z | 179 | NIC |
| 5 | git14 | `t_2612122219286877cc` | `ba8c4b8a6219` | 23:57:45Z | NIC | 2026-12-13T00:00:07Z | 142 | NIC |

Derived wave numbers (all D, this run): squash span **133 s**
(23:55:32Z-23:57:45Z), flip span **26 s** (23:59:41Z-00:00:07Z), span difference
**-107 s**; lags fall strictly 249 -> 244 -> 204 -> 179 -> 142 s (median 204 s)
because 133 s of squashing compresses into 26 s of flipping. The two priced
READY->done values (682 s, 687 s; mean 684.5 s on n=2, named never pooled as a
fleet statistic) sit within 5 s of each other because the READY seconds are 2 s
apart (23:48:19Z / 23:48:21Z) and the flips are 7 s apart — position, not speed.

## Findings (first = do first)

**F1 (5). READY->done is a point value here (687 s) because both hub seconds were
relayed — and the identity closes.** READY 23:48:21Z (B, corroborated tier P by
wave238 before the flips) -> squash 23:55:44Z (M) = 443 s; squash -> done
23:59:48Z (B) = 244 s; 443 + 244 = 687 s exactly (E8). Contrast this seat's wave231
cut, where the READY second was NIC and READY->LANDED was only the
[233 s, 9716 s] band. The relay habit the wave238 study ranked first is what
bought the point.

**F2 (5). The brief relayed READY seconds for only 2 of its 5 allocated seats, so
the same wave prices READY->done for git16/git19 (682 s / 687 s) and leaves
git12/git14/git43 NIC.** Their flip lags are still computable (204 s / 142 s /
179 s, tier D on M+B), but no READY->done point exists for them in any source in
this clone. A wave audit that reports "READY->LANDED 684 s" without the n=2
denominator would be inventing the other three. Denominator first, always.

**F3 (5). Wave239 lags fall by compression (-107 s), not by seat speed.** Squash
span 133 s minus flip span 26 s = -107 s, so each later seat's lag is smaller by
construction (249 -> 142 s, median 204 s). git19's 244 s is position 2 of 5 in
that arithmetic. Quoting any single lag — this row's included — before the span
difference misreads a queue collapse as performance, the same trap wave238
priced at -33 s.

**F4 (4). Almost none of this row's life was landing: 88.6 % elapsed before READY.**
Filed->READY 5329 s of 6016 s filed->done; READY->done is 11.4 %. The pre-READY
leg cannot be split (E2: claim/BURST/mirror all NIC for this row — unlike its
wave231 subject, whose mirror stall was priced at 8979 s). So the honest headline
is not "slow landing" nor "fast landing": it is that the landing path measured
here is the small leg, and the big leg is uninstrumented for this row.

**F5 (4). First-try-in-evidence, and the check-state fault from wave231 did not
recur.** Exactly one squash names the row, no FIX/BURST is relayed, and the landed
blob carries measured Check lines (E6/E9) — the wave231 row followed its own
ranked option B. Bounded form only: hub FIX history is NIC, so this is not an
unqualified per-row PASS (the gate's hold rule, `superleader/land_gate.py:110-119`,
is the mechanism, not evidence about this row's notes).

**F6 (4). Three shas name one landing, and only the squash resolves in clone.**
Payload READY stanza `5df9e95c9c1e` (first commit, tier P at its `:472-475`),
relayed READY sha `46aa7004d889` (tier B, fatal to `cat-file` here), landed squash
`ff8bd8bb05c6860e6210256a5d57df7db91b2317` (tier M). Any audit quoting a builder
sha as the LANDED sha would be wrong by construction; the squash pairing is the
only in-clone identity, and the blob at the squash equals HEAD (E5).

**F7 (3). Refill was fast and the probes agree.** This fill5e row was filed 671 s
after the wave's last flip and 160 s after the second OPEN=0 probe
(2026-12-13T00:08:38Z), which sat 396 s after this row's flip; probes at
00:06:24Z/00:08:38Z both OPEN=0 confirm the zeroing post-landing (tier B). Refill
cadence is not the constraint this wave either.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (makes a
leg a point value or a tight, named bracket), **C2** replayability (a second
reader derives the same numbers from labelled clocks), **C3** cost (5 = a habit
the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span difference before any lag: wave239 is -107 s (flip span 26 s minus squash span 133 s), so lags fall 249 s -> 142 s by construction and git19's 244 s is position 2 of 5, not a speed reading.** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Relay the READY second + sha for every allocated seat on the fill brief, not 2 of 5: it is the only reason git19/git16 price READY->done as points (687 s / 682 s) while git12/git14/git43 stay NIC.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Report the pre-READY share beside every READY->done headline (88.6 % here: 5329 s of 6016 s), because it is the leg no landing-path metric sees and this row cannot even split it (E2).** | 5 | 5 | 5 | 4 | **19** |
| 4 | **Grade first-try in the bounded form — "1 squash, no FIX relayed, hub history NIC" (E9) — and keep measured Check lines inside the pushed tip, as this row's blob does (E6).** | 4 | 4 | 5 | 5 | **18** |
| 5 | **Name the landed identity by the squash sha (M), never by a builder READY sha (B/P): three shas named this one landing and only `ff8bd8b…` resolves in clone (E4/F6).** | 4 | 5 | 5 | 5 | **19** |

**Winner: rule 1 (20/20) — DO THIS FIRST: quote the -107 s span difference before
any wave239 lag.** It costs one subtraction on numbers the audit already has, and
without it the 249 s -> 142 s fall invites exactly the seat-speed misreading F3
refutes. Rule 2 lands next: extending the READY relay from 2 of 5 to 5 of 5 seats
turns every future wave audit's READY->done into point values instead of NIC
cells. Rule 3 keeps the dominant pre-READY leg visible. Rule 5 prevents the
builder-sha/squash-sha conflation F6 documents. Rule 4 keeps "first-try" honest.

### First executable step (follow-up builder row)

Row 1 (habit + template, no new module): in the fill-brief template, relay
`READY at + sha12` for **every** allocated seat (today 2 of 5) and print the wave's
squash span, flip span and span difference next to the `done_at` list, so the next
audit's first lag sentence is the compression sentence. Verify red-first: a wave
brief missing any allocated seat's READY second fails the audit's E3 cell to NIC
(as git12/git14/git43 do here); green when all five cells carry tier-B seconds.
Row 2 (only if a template change is refused): a drain-replay test over the squash
parent chain asserting the audit quotes the span difference before ranking lags.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-9,30`, reference 2026-12-12)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill5e brief (cycle239 replacements) | 2026-12-13 | row `t_26121300111838e186` brief | data (0 d) | five `done_at` stamps, git16/git19 SEEN+READY seconds and shas, probes 00:06:24Z/00:08:38Z OPEN=0, scoped landed >=1019; E3/E7, wave table |
| S2 | Wave239 squash chain replay | 2026-12-12 | `e051b57` (git16) -> `ff8bd8b` (git19, full `ff8bd8bb05c6860e6210256a5d57df7db91b2317`) -> `2dd8983` (git12) -> `cab6886` (git43) -> `ba8c4b8` (git14), parent of `e051b57` is `2136e28` | tool (60 d) | E4/E5, squash stamps 23:55:32Z-23:57:45Z, blob `c98880e1…` equality |
| S3 | The audited payload (this seat's wave231 study) | 2026-12-12 | `studies/git19-wave231-landing-1212.md` at `ff8bd8b`: Check lines `:442-463`, READY stanza `:470-483` | tool (60 d) | E4/E6: measured checks in the landed blob; builder sha `5df9e95c9c1e` |
| S4 | Predecessor wave238 audit (same method) | 2026-12-12 | `studies/git38-wave238-landing-1212.md:22` (READY-pending corroboration), `:102-121` (span-difference form) | tool (60 d) | E3 corroboration; F1/F3 |
| S5 | Supervisor SEEN/READY writers and notes handling | 2026-12-12 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY), last touch `d5cdeba` | method (2 y) | E3/E9 mechanisms |
| S6 | Land gate decision rule | 2026-12-09 | `superleader/land_gate.py:110-119` `decide()`: newest READY, SEEN before it, no FIX after it | tool (60 d) | E9/F5 first-try grading |
| S7 | READY->LANDED latency distribution | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` | method (2 y) | F1 point-vs-band discipline |
| S8 | READY wait from the seat side | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` | method (2 y) | F1/F4: READY->done as lander-queue time |
| S9 | Lander first-try definition | 2026-12-10 | `studies/git48-lander-first-try-rate-1210.md` | method (2 y) | E9/F5 bounded first-try form |
| S10 | Study freshness checker (thresholds + output format) | 2026-12-10 | `tools/study_freshness_check.py` (commit `1a4a4c6`) | tool (60 d) | age classes; CHECK lines below |
| S11 | Mirror-lag precedent (what an unpriced pre-READY leg costs) | 2026-12-12 | `studies/git17-pool-health-mirror-lag-1212.md` | tool (60 d) | E2/F4: why the NIC pre-READY leg is named, not guessed |

Dated tally: S1-S11 = 11 dated sources, all inside their 60-day tool/data or
2-year method class at the 2026-12-12 reference. Proven math (flagged, any age,
not counted): interval subtraction on one named clock; leg-share = leg / age;
span difference = flip span minus squash span; median of five labelled lags;
the 443 + 244 = 687 identity; row-id decode by fixed field offsets.

## Risks and open questions

- Claim/BURST/BRIEF-MIRROR instants for the audited row are NIC (E2): if hub
  notes were ever exported into the clone, the 5329 s pre-READY leg would split
  and F4 would sharpen; until then no split is written.
- READY seconds for git12/git14/git43 are NIC (F2): their READY->done values must
  never be filled from the flip lags or from the n=2 mean 684.5 s.
- The three-sha relationship (E4/F6) is inferred only to the extent that all
  three identifiers are in evidence; the follow-up commits between `5df9e95c9c1e`
  and the relayed `46aa7004d889` tip are not in this clone.
- First-try (E9/F5) is a bounded negative over git + this brief; a hub FIX note
  with no git trace would overturn it and is NIC by construction
  (`notes_of` drops `at`, `burst/supervisor.py:102-106`).
- The kit's FIRST-GO check tool (`tools/test_study_door.py`, named at
  `burst/KIT_PREAMBLE.txt:17`) does not exist in this checkout (measured:
  `ls tools/` shows only `study_freshness_check.py`); this row rides the in-file
  STUDY note above, the same ride as the seat's wave231 and wave238 precedents.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

- READY pending lander: git50/git46 claimed, git23/git45/git48 todo (git23
  recovered RED->READY 00:04:06Z) — context only; this study touches none of them.
- BURST rows claimed/todo on brief-404 mirror (fill10/13/11/5d/2d/1i/1j/4d
  briefs): this brief is readable, so no BRIEF-MIRROR wait was taken.
- Scoped landed >=1019 (cycle239) — context only; this study adds no count.

## FILES

`studies/git19-wave239-landing-1212.md` (new — this file only)

## Check lines

Each recorded number below is the command's own output, measured on the final
content of this file in this clone:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git19-wave239-landing-1212.md` -> `40` (exit 0; floor >= 5 met).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git19-wave239-landing-1212.md --today 2026-12-12` ->
  `studies/git19-wave239-landing-1212.md: dated=12 oldest=2026-12-09
  reference=2026-12-12` (exit 0; no STALE).
- Stand-down: `git log --all -- studies/git19-wave239-landing-1212.md` -> 0 commits before this write; brief CHECK and freshness both exit 2 on the absent file (red first, recorded above).
- Subject identity: `git show -s ff8bd8b` -> committer 2026-12-12T18:55:44-05:00 =
  23:55:44Z, parent `e051b579`, 1 file / +495; blobs at `ff8bd8b` and HEAD both
  `c98880e12419da3ca2afbb92412e10eb04d043a2`; `git cat-file -t 46aa7004d889` ->
  fatal (absent); `git log --all --grep=t_2612122219327d87a3` -> 1 line.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in
  176.45s (0:02:56)` (exit 0; this study adds one markdown file and changes no code).
- git status: only this studies file added by this row; the harness's own
  uncommitted `opencode.json` rewrite is never staged (tracked file, modified
  before this row's first edit).

## READY line

READY burst/t_26121300111838e186 — branch `burst/t_26121300111838e186`; the commit
that adds this file's complete content is named in the row note with this READY
(the supervisor posts `READY burst/t_26121300111838e186 <sha12>`,
`burst/supervisor.py:538`). The CHECK outputs above go on the row note with the
READY, per Done-when 3, and the suite pass count travels on the closing RESULT line.

## Row handoff note (for row `t_26121300111838e186`)

- ASKS -> BEST -> DATA -> PLAN in one line: audit the fill11 wave's git19 landing
  from git and the byte-stable landed blob (hub NIC by construction), publish
  READY->done as a 687 s point on relayed seconds, quote the -107 s span
  difference before any lag, name the 2-of-5 READY-relay denominator, and land
  one file with measured checks.
- First executable step (ranked rule 1 + rule 2): print squash span, flip span
  and span difference with the `done_at` list on the next fill brief, and relay
  READY at/sha for every allocated seat; red-first on any NIC READY cell.
- Only file changed by this row: `studies/git19-wave239-landing-1212.md` (new).
