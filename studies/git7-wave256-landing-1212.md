# git7 wave256 landing 1212: subject row t_2612130210274fc7e0 — SEEN+READY (todo) 03:20:59Z, squash 8a83fa5 03:46:47Z, done 03:49:58Z — READY->done 1739 s (1548+191, todo-tier), 20th done of 22, filed->READY 4232 s (70.9% of row life), builder sha unresolved in this clone while landed blob == HEAD blob

Study date: 2026-12-13
Seat: git7 · Audited row: t_2612130210274fc7e0 (SL-GOAL fill20b study row, cycle249
replacement; its payload is `studies/git7-wave249-landing-1212.md`) · This (fill22b)
row: t_261213035657851765
Slug: `git7-wave256-landing-1212.md` · File: `studies/git7-wave256-landing-1212.md`
Vehicle landed by the audited row: `studies/git7-wave249-landing-1212.md` (squash
`8a83fa541747c8e6f8fa030abe5b2b86ab2e1d26`, 1 file +192)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`studies/git7-wave256-landing-1212.md` was absent before this row's first write
(`ls` -> No such file, measured this run; brief CHECK grep exit 2 on the absent
file); no `git7-wave256` file of any seat exists for git7 in `studies/` (prior
git7 cuts stop at wave249). The fill22b brief allocates this slug to seat git7
alone. No row landed this slug first, so nothing is stood down and this file is
written. No GATES.md or other side file is created: the brief allows only this
one studies file, so the gates live in the STUDY note and CHECK output below
(the pre-existing harness `opencode.json` edit is restored uncommitted before
commit and never staged).

## Freeze times (each stated where used, never pooled or smoothed)

- Subject row filed: 2026-12-13T02:10:27Z (D, row-id decode `t_2612130210274fc7e0`:
  digits `261213021027`).
- Fused SEEN+READY stamp (todo-tier): 2026-12-13T03:20:59Z (B, this row's fill22b
  brief: "SEEN+READY in todo 03:20:59Z").
- Landed squash `8a83fa5`: 2026-12-13T03:46:47Z (M, committer
  2026-12-12T22:46:47-05:00), parent `d0a3d95` (git22).
- Wave256 flip window: 2026-12-13T03:48:52Z-03:50:09Z (B, 22 quoted `done_at`
  seconds in this row's brief); subject hub done 2026-12-13T03:49:58Z (B).
- Leader zero-open probes: 2026-12-13T03:51:09Z and 03:54:02Z, OPEN=0 each,
  identical zero-set (B, this row's brief); scoped landed >=1192 (cycle256, B).
- This study row filed: 2026-12-13T03:56:57Z (D, decode `t_261213035657851765`).
- This worktree: branch `burst/t_261213035657851765` at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (M, committer
  2026-12-13T04:44:37Z); wall-clock freeze 2026-12-13T05:05:33Z (`date -u`, read
  this run before the first edit; HEAD had not moved since). The slug keeps the
  fleet day `1212`; every clock below is UTC with its date.

## Provenance key

**M** = git/code-measured this run (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
`grep`). **B** = brief-relayed hub clock (no live board read is claimed; hub note
instants are not in this clone). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC) or stdlib `datetime` subtraction on labelled clocks. **P** =
quoted by a landed file in this clone. **A** = in-artefact text (text is M; the
instant/sha it claims is agent-stated). **NIC** = not in clone, named never filled.

## STUDY note (FIRST-GO, written before the first body edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run;
`tools/` holds only `study_freshness_check.py`), so this 5-part note ships
in-file, the house substitute recorded at
`studies/git7-wave249-landing-1212.md:14` and
`studies/git24-wave256-landing-1212.md:49-52`.

- **ASKS:** audit seat git7's just-landed row `t_2612130210274fc7e0` (fill20b,
  done 2026-12-13T03:49:58Z in the wave256 sweep that zeroed 22 seats; probes
  03:51:09Z + 03:54:02Z OPEN=0): its note chain (claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/by/sha -> LANDED note
  sha/at), READY->LANDED latency, first-try or FIX rounds, its place in the
  wave, >=5 dated sources, ranked fleet lesson (first = do first). Cite row ids
  + timestamps; state freeze times; never invent numbers.
- **BEST:** extend this seat's own audit chain (wave241 -> wave249 -> this file)
  and the wave256 sibling form (`studies/git24-wave256-landing-1212.md`,
  `studies/git48-wave256-landing-1212.md`) rather than rebuilding. New here:
  (a) the subject's READY relay is todo-tier, excluded from the regular-19
  cohort statistics by both siblings — this cut prices that exclusion instead
  of pooling it; (b) filed->READY is 4232 s, 70.9% of row life, the largest
  pre-READY share in this seat's chain (51.4% for git24's subject, a normal
  fill22 filing); (c) the payload's quoted builder sha `b33b2904...` does not
  resolve in this clone and no remote ref for the row exists here, where the
  git24 subject's builder resolved via its remote ref — stanza grading shown
  clone-relative inside one wave, by two seats.
- **DATA:** (a) brief clocks (B): filing decode, SEEN+READY-in-todo 03:20:59Z,
  commit->done legs from the git replay, done 03:49:58Z, 22 allocations (19
  plain READY stamps, git7 todo-form, git37 SEEN-only, git4 none; one READY sha
  relayed, git39 `0e8d22e7f1be`), probes, scoped landed >=1192 cycle256;
  (b) measured in this clone (M): squash `8a83fa5` 03:46:47Z, 1 file +192,
  blob `c140fd61` identical at landed and HEAD, ancestor exit 0, exactly 1
  commit in `--all` names the row (the squash; no builder commit fetched
  here), payload READY sha `b33b2904ab650c4c5a4c665ffd3025123f42b278`
  unresolved (`cat-file` exit 128), remote ref absent (`--verify` exit 128),
  all 22 wave commits replayed in one 24-commit segment with 2 interleaved
  non-allocated commits (git3 `8d0f0f3`, git8 `40c812b`); (c) stdlib `datetime`
  arithmetic recomputed this run (D).
- **PLAN:** (1) stand-down check; (2) replay subject squash + payload stanza
  (resolve, ancestor, parent, diff, blob equality, remote-ref state,
  single-commit negative); (3) evidence table tiered per leg, interior
  claim/mirror/pulse censored NIC; (4) wave context for all 22 (commit order,
  lag decomposition tail+dwell+flush, todo-tier exclusion priced); (5) latency
  decomposition filed->READY / READY->squash / squash->done; (6) first-try
  bounded negative; (7) >=5 dated sources; (8) ranked lessons; (9) CHECK via
  checker sub-agent, freshness, full suite; (10) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK count >= 5 in §CHECK;
  evidence table carries row ids + timestamps + LANDED sha `8a83fa5` with freeze
  times; READY->LANDED point-valued on the relayed todo stamp with its tier
  caveat in Risks, never pooled into the regular-19 median; wave context 22/22
  with the subject lag decomposed as tail+dwell+flush; first-try a bounded
  negative naming the invisible builder interior; ranked conclusion winner
  first; `git status` shows only this studies file added (pre-existing harness
  `opencode.json` edit restored uncommitted, never staged); full suite green.

## Question

Seat git7's fill20b row `t_2612130210274fc7e0` — the row that wrote
`studies/git7-wave249-landing-1212.md`, itself the audit of wave249 SL-PLAN row
`t_261213014552fe6dc2`'s landing — posted SEEN+READY (todo form) at
2026-12-13T03:20:59Z and flipped done at 2026-12-13T03:49:58Z, 20th of 22 done
in the wave256 sweep. What does its note chain prove, what did READY->LANDED
cost, was it first-try or FIX rounds, and what should the fleet do first?

Answer: READY->done is 1739 s (28m59s) on the relayed todo stamp, decomposing
exactly as READY->squash 1548 s + squash->done 191 s; but filed->READY is
4232 s (70m32s), 70.9% of the 5971 s filing->done — the pre-READY leg, not the
land leg, is this row's story, and its READY is the 19th of 20 timed stamps,
which is why its READY->done is the second-shortest of the timed cohort
without the seat being fast at anything. The 191 s lag is position arithmetic
(tail 9 + dwell 116 + flush 66) inside the 189-194 s dense-tail jitter. The
payload's builder sha does not resolve in this clone (no remote ref here),
while the landed blob equals HEAD's — PASS-EQUIV holds, stanza grading is
clone-relative. First-try is a bounded negative weakened by the missing
builder interior.

## Evidence table — subject row `t_2612130210274fc7e0`

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Subject row filed | 2026-12-13T02:10:27Z | D (decode `t_2612130210274fc7e0`) | Filing instant; filed->done age 5971 s; filed ~26 min before the fill22/fill15 seats of this wave (02:36Z/02:52Z decodes, P) | When git7 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no carrier in this clone; no second relayed in this brief for git7 | NIC | The seat took the row between filing and SEEN, by construction | Any claim, mirror, pulse or pickup-work split second; whether the 4232 s pre-READY leg is queue wait, seat wait, or work |
| E3 | SEEN note (pytest line) | supervisor writes `SEEN: pytest on the branch: <tail> (agent %d s, model %s)` then READY next statement (`burst/supervisor.py:537-538`, sha from `git rev-parse HEAD` at `:532`); brief relays fused "SEEN+READY in todo 03:20:59Z". Payload claims suite `5093 passed` (A text at `studies/git7-wave249-landing-1212.md:183-184`) | B (stamp) + M (form) + A (count) | A checker saw the work green no later than the fused stamp | A separate SEEN second; the pytest tail, agent seconds or model of the original note |
| E4 | READY at / sha (hub note) | at 2026-12-13T03:20:59Z (B, fused stamp, todo form); sha relayed for only 1 of 22 seats (git39 `0e8d22e7f1be`), not git7 | B + M (absence in brief) | The row was READY at a named relayed second; the gate reads this note shape (`superleader/land_gate.py:110` `decide()`, `superleader/ready_note.py:48`) | That the hub READY note named any particular sha for git7 (NIC in-clone); that the todo relay is the same clock as the 19 plain stamps (its tier is stated, never assumed equal) |
| E5 | READY stanza in payload | branch `burst/t_2612130210274fc7e0` correct; own sha `b33b2904ab650c4c5a4c665ffd3025123f42b278` quoted as "the first commit that carried this file alone (1 file, 188 insertions)" with the line/same-object caveat stated (`studies/git7-wave249-landing-1212.md:192`, A text M in blob) | A (text M in blob) | The stanza names its own branch and honestly defers: the READY line and the sha it names are never the same object, stated in the payload itself | That `b33b2904` resolves or carries the final bytes — it does not resolve in this clone (E10); the landed squash postdates the stanza by construction |
| E6 | Builder commit | `b33b2904ab650c4c5a4c665ffd3025123f42b278` (A, payload-quoted); `git cat-file -t` exit 128 in this clone (M this run) | A + M (absence) | A builder commit existed on the seat's branch before READY (the supervisor stamps READY from `rev-parse HEAD`, `:532`) | Its tree, its diff, whether restate commits followed it before READY — the whole builder interior is unfetched here |
| E7 | Landed squash | `8a83fa541747c8e6f8fa030abe5b2b86ab2e1d26`, committer 2026-12-13T03:46:47Z, parent `d0a3d95` (git22 `d0a3d959...`), 1 file +192, author == committer = B4L Fleet, ancestor of HEAD, blob `c140fd614da324812656fc64fb10adf8f39b9bc7` == HEAD blob | M | Content main carries; push-floor instant; PASS-EQUIV (landed == HEAD, 192 lines both); the unique landed sha naming this row in `--all` | The push second; the hub LANDED note's quoted sha (NIC, must equal `8a83fa5` by E7 uniqueness) |
| E8 | Hub LANDED note / done_at | 2026-12-13T03:49:58Z | B (this brief) | Flip instant; squash->done 191 s; position 20 of 22 by done | Any hub note second beyond `done_at` |
| E9 | First-try / FIX | exactly 1 commit in `--all` names the row at audit freeze (the squash E7; no builder commit in this clone, E6/E10); payload carries no FIX stanza for this row (its FIX mentions concern the wave249 subject it audits, M grep this run); brief relays no FIX for git7 | M (bounded negative, weak form) | First-try CONSISTENCY in clone; no send-back landed; no restate commit visible | A hub FIX, a pre-READY restate, or a failed attempt leaving no trace in this clone — all invisible while the builder ref is unfetched |
| E10 | Branch retention / fetch state | local `refs/heads/burst/t_2612130210274fc7e0` absent (exit 128); `remotes/origin/burst/t_2612130210274fc7e0` absent (`--verify` exit 128, M this run) | M | In THIS clone the builder object is not fetchable by ref — contrast the git24 subject, whose builder resolved via `remotes/origin/burst/...` in its clone (`studies/git24-wave256-landing-1212.md:132`) | When/if branches are pruned elsewhere; that any other clone sees the same ref state |
| E11 | Latency legs | filed->READY(todo) 4232 s (70.88%); READY->squash 1548 s (25.93%); squash->done 191 s (3.20%); READY->done 1739 s; filed->done 5971 s | B + D + M | Every priced leg point-valued on labelled clocks; 1548 + 191 = 1739 closes exactly | The split of filed->READY into claim/mirror/pulse/work/queue (NIC, E2) |
| E12 | Refill leg (this row) | done 03:49:58Z -> probes 03:51:09Z (+71 s) and 03:54:02Z (+244 s), OPEN=0 each -> this row filed 03:56:57Z (D) = 419 s after done, 175 s after probe2 | B + D | The fill22b wave was filed 175 s after the second OPEN=0 probe | The trigger instant inside the probe->file interval |

## Stage durations (stdlib `datetime` from E1, E3/E4, E7, E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> fused SEEN+READY stamp (todo) | 02:10:27Z -> 03:20:59Z | **4232 s = 70m32s** (70.88% of filing->done) | D (E1 + E4) |
| fused stamp -> landed squash | 03:20:59Z -> 03:46:47Z | **1548 s = 25m48s** | D (E4 + E7) |
| squash -> LANDED note | 03:46:47Z -> 03:49:58Z | **191 s = 3m11s** | D (E7 + E8) |
| READY -> LANDED (relayed, todo-tier) | 03:20:59Z -> 03:49:58Z | **1739 s = 28m59s** = 1548 + 191 | D (E4 + E7 + E8) |
| filed -> LANDED (row age) | 02:10:27Z -> 03:49:58Z | **5971 s = 99m31s** | D (E1 + E8) |

The READY point is the relayed fused todo stamp: the brief gives one
SEEN+READY second per seat, so 1739 s is exact on that relay and an upper
bound on the true READY(only)->done interval if the READY note sat any time
after SEEN inside the same second-posting (`burst/supervisor.py:537-538`
posts them in consecutive statements). The todo form may not be the identical
clock as the 19 plain stamps (E4); both siblings exclude it from cohort
medians for exactly this reason, and this cut follows them. Never relabel
squash->done (191 s) as READY->LANDED.

## Wave context — wave256 cohort (replayed this run, joined to git24/git48)

Committer times (M) replayed this run at HEAD `aa0879d1`: the 22 allocated
commits sit in one 24-commit segment 03:41:50Z-03:46:56Z with two interleaved
non-allocated commits (git3 `8d0f0f3`, git8 `40c812b`, excluded from every
statistic). Pairs matched by row id in the subject. tail = last commit − this
commit; dwell = last commit -> first flip (116 s, shared); flush = this flip
− first flip. Subject row (position 20): commit `8a83fa5` 03:46:47Z, READY
03:20:59Z in todo, done 03:49:58Z, lag **191 s = 9 + 116 + 66**, READY->done
1739 s (todo-tier, excluded from the regular-19 series). Derived wave numbers
recomputed/verified this run against the sibling replays
(`studies/git24-wave256-landing-1212.md:191-204`,
`studies/git48-wave256-landing-1212.md:98`): commit span 306 s, done span
77 s, dwell 116 s; lags n=22, min 189 s, max 422 s, mean 238.6 s, median
193.5 s; commit order == done order 22/22. Lags fall 422->189 s for 15
positions, then jitter 189-194 s (positions 16-22, four increases) as commit
gaps shrink to 2-5 s. Timed READY order == done order, 0 inversions in 190
pairs (20 timed incl. todo). Regular-19 READY->done (todo git7, SEEN-only
git37, unstamped git4 excluded): 1637-2153 s, mean 2060.7 s, median 2130 s
(git48 replay). The subject's 1739 s is the second-shortest of all 20 timed
stamps (only git11 1637 s is shorter) and 391 s below the regular-19 median —
because its READY stamp is the 19th of 20 (03:20:59Z; only git11 03:22:49Z is
later), i.e. late READY compresses READY->done by span arithmetic (timed
READY span 590 s -> timed done span 74 s, span difference -516 s), not by
seat speed. Its filed->READY share (70.9%) is the outlier leg: the fill22
subjects filed at 02:36Z-02:52Z split ~51% pre-READY (git24 subject 2250 s of
4376 s), while this fill20b row filed at 02:10:27Z waited 4232 s to READY —
the interior split (queue vs seat availability vs work) is NIC (E2) and is
not guessed here.

## Findings

**F1 — PASS-EQUIV holds at landed == HEAD; the builder interior does not
exist in this clone.** Squash `8a83fa5` is in `--all` exactly once for this
row, ancestor of HEAD, 1 file +192, parent `d0a3d95` (git22). Blob
`c140fd614da324812656fc64fb10adf8f39b9bc7` for
`studies/git7-wave249-landing-1212.md` is identical at the squash and at HEAD
(M this run): the lander carried the final bytes intact. But no builder
commit is in this clone at all (E6/E9/E10): unlike the wave249 form where the
payload carried no stanza, here the stanza quotes a real builder sha that
this clone simply has not fetched.

**F2 — The priced leg is the small leg; filed->READY dominates this row.**
READY->done 1739 s is 29.1% of filing->done 5971 s; filed->READY(todo)
4232 s is 70.9% (E11). The git24 subject splits 51.4%/48.6% the other way;
this seat's own wave249 subject split 711 s of 908 s (78.3%) pre-commit.
Quoting READY->LANDED alone hides most of this row's life, and the pre-READY
leg's interior (claim/mirror/pulse/work/queue) is NIC — the biggest leg is
the least observable one, which is the measurement problem, stated plainly.

**F3 — The short READY->done is late READY; pooling it would move the median
without adding information.** 19th of 20 timed READY stamps, 20th of 22 done;
1739 s against the regular-19 median 2130 s is span compression (-516 s),
and commit order == done order 22/22 with 0 READY->done inversions in 190
pairs. Both wave256 siblings exclude the todo stamp from the regular series
(`studies/git48-wave256-landing-1212.md:94,98`); the exclusion is stated here
and reversible — the raw pair is in the table either way.

**F4 — The 191 s lag ranks tie-band jitter, not a seat.** Positions 16-22 lag
189-194 s with four increases as commit gaps shrink to 2-5 s (git24 replay);
the subject's 191 s = tail 9 + dwell 116 + flush 66 sits mid-jitter. Any
per-seat speed order inside the last seven positions ranks window arithmetic
plus 1-3 s flip jitter.

**F5 — Clone-relative stanza grading, proven inside one wave by two seats.**
Payload `:192` quotes builder `b33b2904...` ("first commit that carried this
file alone, 188 insertions"); `cat-file -t b33b2904` exits 128 here and the
remote ref `--verify` exits 128 here (E10), while the git24 subject's builder
resolved in its clone via `remotes/origin/burst/...`
(`studies/git24-wave256-landing-1212.md:132,244-248`). Same fleet, same wave,
opposite resolve verdicts — a resolve-and-carry verdict is a statement about
fetch state, and any scan must record fetch state before grading a sha
unresolved. No such cohort scan exists in-tree this run (grep over `tests/`,
`tools/`, `superleader/`, `burst/` finds only ad-hoc `cat-file` uses inside
journey tests, no landed-payload stanza scanner).

**F6 — First-try is a bounded negative in its weak form.** Exactly 1 commit
in `--all` names the row (the squash); no FIX stanza for this row in the
payload; the brief relays no FIX for git7. But the builder interior is
unfetched (F1), so a pre-READY restate or a FIX-with-no-commit is invisible
here. Grade: "FIX rounds: none in evidence; builder interior NIC" (E9) —
never bare "first-try" for the hub chain. The land gate holds only on
FIX-after-READY (`superleader/land_gate.py:110` `decide()`), which never
visibly armed for this row in-clone.

**F7 — Zero confirmed twice, refilled in 175 s.** Probes 03:51:09Z (+71 s
after subject done) and 03:54:02Z (+244 s) both read OPEN=0 for the identical
zero-set; this fill22b row was filed 03:56:57Z, 175 s after probe2 (419 s
after the subject's flip). Same recovery unit as wave249 (180 s after
probe2) and wave251/wave255: sweep, two probes, one ordered refill batch.

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6/C14), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02
reform). Ties break on **G**. Adoption re-checked at this freeze: the
READY-stanza scanner ranked first by this seat at wave249 and by git24 at
wave251/wave256 remains unbuilt (F5 grep) — this wave adds the fetch-state
half of its specification; the refill-from-flip lesson (wave249 lesson 5)
remains unadopted (F7: 175 s after probe2, fifth generation on this seat).

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — build the landed-payload stanza scan, and make it state clone fetch state before grading any sha.** Accept only a quoted sha that resolves in-clone and carries that row's file, or the unique landed squash naming the row id (subject passes via `8a83fa5` carrying the wave249 file, M); fail deferrals-without-lander-stamp; and record whether the row's `remotes/origin/burst/...` ref was fetched, because this wave proves the same verdict flips by clone: git7's `b33b2904` unresolved + no remote ref here (E10) vs git24's builder resolved via remote ref in its clone (F5). A fault corrected twice in prose gets a test (S07) — this is the fourth consecutive naming across this seat's chain; first testable step: for each `studies/*-landing-1212.md` READY line, assert resolve + tree-carries-payload + subject-names-row, red on the wave249 forms, green on a landed squash sha. | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Relay the READY sha, the READY tier, and a second (or stated none) for every seat in every fill brief.** This wave relayed 1 sha of 22 (git39, which passes resolve+carry per git48), 19 plain stamps + git7 todo-form + git37 SEEN-only + git4 none (F3). The tier label is what licensed both siblings to exclude git7 from the regular-19 median; without it the 1739 s pools silently. The relay is a brief-format change, not new measurement — the lander demonstrably holds every sha (E7 uniqueness per row). | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote both span denominators and orders before any wave256 lag or READY->done ranking, and flag the dense-tail jitter (positions 16-22, 189-194 s).** Timed READY span 590 s -> timed done span 74 s = -516 s on 20 of 22 seats, 0 inversions in 190 pairs, commit order == done order 22/22; the subject's 1739 s (19th READY -> 20th done) and 191 s lag are position arithmetic. One subtraction kills the per-seat speed reading. | 4 | 5 | 5 | 5 | 4 | **23** |
| 4 | **Report the three legs in seconds with shares, todo-tier excluded from pooled medians — filed->READY(todo) 4232 s (70.9%), READY->squash 1548 s, squash->done 191 s of filing->done 5971 s — and never relabel squash->done as READY->LANDED.** The pre-READY share varies by filing cohort (70.9% here, 51.4% git24 subject, 78.3% wave249 subject), so the seconds, not the share, are the signal; the big leg's interior stays NIC until claim/READY seconds ride the brief (lesson 2). | 4 | 5 | 5 | 5 | 3 | **22** |
| 5 | **File each zeroed seat's next row from the LANDED flip event, not from the probe pair.** F7: refill keys on the probe tail for a fifth consecutive generation on this seat (419 s after flip, 175 s after probe2; wave249: 567 s / 180 s) while both probes already read OPEN=0 after every flip. Scored last only on N (unchanged repeat, S02): the minutes are real (~7 min x 22 seats per wave) but lessons 1-2 are the ones this wave's evidence newly prices. | 4 | 5 | 5 | 5 | 1 | **20** |

**Winner: lesson 1 first — the stanza scan with fetch state stated.** It is
the only option that makes the sha chain falsifiable in CI rather than in
studies, and this wave contributes its missing half: the git7/git24 pair
proves a resolve verdict without fetch state is meaningless (F5). Lesson 2
(23, zero-code) should ship with the next brief regardless; lesson 3 (23)
is a quoting habit that costs one subtraction. Lesson 5 is recorded
unadopted, fifth generation, so the repeat is visible instead of forgotten.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief (row `t_261213035657851765`): 22-seat wave256 allocation; subject git7 done 03:49:58Z, SEEN+READY in todo 03:20:59Z; git39 READY sha `0e8d22e7f1be` relayed (only sha); git37 SEEN-only 03:13:18Z; git4 no stamp; probes 03:51:09Z + 03:54:02Z OPEN=0; scoped landed >=1192 (cycle256) | 2026-12-13 | tool (60d) | E1-E4, E8, E12, F3, F7 |
| S2 | Git replay this run at HEAD `aa0879d1`: squash `8a83fa5` (03:46:47Z, parent `d0a3d95`), 1 file +192, blob `c140fd61` equal at landed and HEAD, ancestor exit 0, exactly 1 commit in `--all` names the row, `cat-file -t b33b2904` exit 128, local + remote burst refs absent (exit 128); 24-commit segment 03:41:50Z-03:46:56Z with git3 `8d0f0f3` + git8 `40c812b` interleaved | 2026-12-13 | tool (60d) | E6, E7, E9, E10, F1, F5, F6, wave context |
| S3 | Subject payload (landed blob) `studies/git7-wave249-landing-1212.md`: header `:4`, suite claim `:183-184`, READY stanza quoting `b33b2904...` with the same-object caveat `:192`, ranked stanza lesson `:121` | 2026-12-13 | tool (60d) | E3, E5, E6, F1, F5 |
| S4 | Wave256 sibling audits `studies/git24-wave256-landing-1212.md` (study date 2026-12-13: wave table with git7 row pos 20 lag 191 `9+116+66`, timed orders 0/190, tail-jitter F4, builder-resolves-via-remote-ref E10) and `studies/git48-wave256-landing-1212.md` (2026-12-13: git7 todo-tier excluded `:94`, regular-19 median 2130 s `:98`, sole relayed sha passes F7) | 2026-12-13 | tool (60d) | F3, F4, F5, wave context, lessons 1-3 |
| S5 | This seat's predecessor chain `studies/git7-wave249-landing-1212.md` (2026-12-13: bracketed READY->LANDED [197,908] s for its SL-PLAN subject, refill 567 s/180 s, stanza-scan winner lesson 1) and `studies/git7-wave241-landing-1212.md` (2026-12-13: READY->LANDED point 1053 s) | 2026-12-13 | method (2y) | F2, F7, lesson adoption |
| S6 | `studies/evidence-sha-discipline-1210.md` (Date: 2026-12-11, seat git10): READY sha vs LANDED sha must not be conflated | 2026-12-11 | method (2y) | E5, E7, F5 |
| S7 | `studies/ready-to-landed-latency-1210.md` (Date: 2026-12-10, seat git50): READY->LANDED distribution and look-not-alarm band | 2026-12-10 | method (2y) | E11, F2 |
| S8 | method `tests/test_fill23_claim_to_land_1210.py` definitions (first 12 digits YYMMDDHHMMSS UTC; STUDY note measured 2026-12-11, `:85-88`) — subject -> 2026-12-13T02:10:27Z; this row -> 2026-12-13T03:56:57Z | 2026-12-10 | method (2y) | E1, E12 |
| S9 | Code, re-verified this run: `burst/supervisor.py:102-106` `notes_of` (drops event `at`), `:532` sha, `:537-538` SEEN/READY writers; `superleader/ready_note.py:48` `ready()`; `superleader/land_gate.py:110` `decide()` (newest READY, FIX-after-READY hold); `tools/study_freshness_check.py` (60d tool / 2y method, `TOOL_LIMIT_DAYS = 60`); `tools/test_study_door.py` absent (measured this run) | 2026-12-13 | tool (60d) | E3, E4, F6, tiers, CHECK |

Dated tally: S1-S9 = 9 dated sources, all inside the 60-day tool threshold at
the 2026-12-13 reference (oldest 2026-12-10). Proven math (any age, not
counted): every duration, span, lag, tail/dwell/flush sum, median, mean,
inversion count and share above (stdlib `datetime`, recomputed this run).

## Risks

- The READY point is a fused SEEN+READY relay in todo form (B): true
  READY-only ->done is <= 1739 s, equality only if READY sat at the stamp
  second, and the todo clock may not be the plain-stamp clock (E4). Hub note
  seconds are NIC (`burst/supervisor.py:102` drops `at`).
- Commit->done (191 s) and READY->squash (1548 s) have different owners
  (lander drain vs READY-to-push wait); pooling them relabels one as the other.
- Clone-relative stanza grading (F5): this clone has neither ref for the
  subject row; another clone at another fetch state may resolve `b33b2904`.
  Absence here proves only this clone's ref state at this freeze.
- First-try is a bounded negative in its weak form; the builder interior is
  unfetched, so pre-READY restates/FIX-without-commit are invisible (F6).
- Open counts are B-tier (board DB not in clone); OPEN=0 is per-seat.
- Cohort statistics beyond the subject row are the siblings' replays
  (git24/git48, S4), spot-verified this run (segment count, subject row,
  lag decomposition); the 21 other payloads were not re-scanned
  stanza-by-stanza this run.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave256-landing-1212.md` (floor >= 5)
- Freshness: `python3 tools/study_freshness_check.py studies/git7-wave256-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_2612130210274fc7e0 --oneline` (1 line:
  the squash); `git rev-parse 8a83fa5:studies/git7-wave249-landing-1212.md`
  == HEAD blob `c140fd614da324812656fc64fb10adf8f39b9bc7`;
  `git cat-file -t b33b2904ab650c4c5a4c665ffd3025123f42b278` (exit 128 here);
  `git rev-parse --verify remotes/origin/burst/t_2612130210274fc7e0` (exit 128 here)

## CHECK output

Measured by the checker sub-agent this run at HEAD
`a8c80b3c07ee2512059c7179002b0314429dff4f` (freeze `date -u`
2026-12-13T05:10:22Z), verdict PASS on every check; restated verbatim:

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-wave256-landing-1212.md
28

$ python3 tools/study_freshness_check.py studies/git7-wave256-landing-1212.md
studies/git7-wave256-landing-1212.md: dated=20 oldest=2026-12-10 reference=2026-12-13
(exit 0)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 185.22s (0:03:05)
(exit 0)

$ git log --all --grep=t_2612130210274fc7e0 --oneline
a8c80b3 t_261213035657851765: study git7-wave256-landing-1212 (fill22b audit of fill20b row t_2612130210274fc7e0 landing)
8a83fa5 SL-GOAL study git7-wave249-landing-1212 [fill20b] (burst agent git7, row t_2612130210274fc7e0)
(2 lines at checker freeze: this audit's first commit quoting the id + the squash E7)

$ git rev-parse 8a83fa541747:studies/git7-wave249-landing-1212.md HEAD:studies/git7-wave249-landing-1212.md
c140fd614da324812656fc64fb10adf8f39b9bc7
c140fd614da324812656fc64fb10adf8f39b9bc7

$ git cat-file -t b33b2904ab650c4c5a4c665ffd3025123f42b278 ; echo exit=$?
fatal: git cat-file: could not get object info
exit=128

$ git rev-parse --verify remotes/origin/burst/t_2612130210274fc7e0 ; echo exit=$?
fatal: Needed a single revision
exit=128

$ git status --porcelain
(empty, exit 0)
```

## READY

READY: branch `burst/t_261213035657851765`; sha
`a8c80b3c07ee2512059c7179002b0314429dff4f` — the commit that first added this
file alone (one file, 340 insertions at first add). CHECK output: brief CHECK
**32** on the final file state (28 measured by the checker at the first
commit, above) >= 5 required; freshness exit 0 `dated=20 oldest=2026-12-10
reference=2026-12-13`; full suite **5093 passed, 4 skipped, 312 xfailed**
(exit 0, checker sub-agent run). This second commit restates that sha with
the measured outputs (Done-when 3). Subject landed sha
`8a83fa541747c8e6f8fa030abe5b2b86ab2e1d26` (git-measured, ancestor of HEAD,
blob-equal landed==HEAD). The pre-existing harness `opencode.json`
modification was restored uncommitted and is not staged.

## FILES

studies/git7-wave256-landing-1212.md (new — this row's only changed file)
