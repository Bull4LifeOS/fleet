# git38 wave252 landing 1212: auditing my own fill20b row t_2612130210382f4e3e — SEEN+READY 02:30:09Z (exact, no sha relayed), squash `9bb3b6e` 02:41:13Z, done 02:44:06Z — READY->done 837 s as a point (664 s READY->squash + 173 s squash->done), filed->done 2008 s with 58.3% pre-READY, position 9 of 15 in squash order = done order = READY order excluding the git43 anomaly (17 relayed becomes 14 valid), span difference -22 s

Study date: 2026-12-13
Seat: git38 · Audited row: t_2612130210382f4e3e (SL-GOAL fill20b study row, cycle249
replacement; its payload is `studies/git38-wave249-landing-1212.md`) · This (fill15)
row: t_261213025238934b96
Slug: `git38-wave252-landing-1212.md` · File: `studies/git38-wave252-landing-1212.md`
Vehicle landed by the audited row: `studies/git38-wave249-landing-1212.md` (squash
`9bb3b6e795b84458d1e9899be98b817b6e265de5`, 1 file +271 -0)

## Stand-down (Done-when 0, measured 2026-12-13T03:04:27Z this run)

`test -e studies/git38-wave252-landing-1212.md` -> ABSENT before this row's first write;
no `wave252` slug exists in `studies/` for any seat (measured this run); brief CHECK red
before the write (file absent). No row landed this slug first, so nothing is stood down
and this file is written.

## Freeze times (each stated where used, never smoothed)

- Brief freeze (tier B): this row's fill15 brief (cycle252 replacements for the seats
  zeroed by the 02:43-02:44Z sweep tranche); burst_lander done window
  02:43:41Z-02:44:22Z, leader probes 2026-12-13T02:47:23Z and 2026-12-13T02:49:52Z
  each OPEN=0 (identical zero-set), scoped landed >=1140 (cycle252). This worktree
  branch is `burst/t_261213025238934b96` at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`, committer
  2026-12-12T21:41:29-05:00 = 2026-12-13T02:41:29Z (tier M).
- Repo freeze (tier M): HEAD `fead2d08` (above), which is itself the last (15th)
  allocated squash of this wave; the audited squash `9bb3b6e` is an ancestor of HEAD
  (`git merge-base --is-ancestor` exit 0, measured this run).
- Wall-clock freeze (tier M): 2026-12-13T03:04:27Z (`date -u`, read this session before
  the first edit to this file; the slug keeps its fleet `1212` form).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids).
**B** = brief-relayed hub clock (no live board read is claimed this run; hub note instants
are not in this clone — the board dir is gitignored `.gitignore:8`, and `notes_of` drops
`at`, `burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits as
YYMMDDHHMMSS UTC). **P** = quoted by a landed file in this clone.
**NIC** = not in clone, named and never filled. There is no **B~** here for git38: this
brief relays its READY second exact (02:30:09Z, no tilde) — but the git43 line relays a
second that predates that row's filing, so git43's READY is tier B-invalid, not B~
(E9/F6).

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured: `tools/` holds only
`study_freshness_check.py`), so this 5-part note ships inside the row's only file,
as in `studies/git38-wave249-landing-1212.md:43-86`.

- ASKS: audit my own just-landed fill20b row t_2612130210382f4e3e (brief: SEEN+READY
  02:30:09Z, done 02:44:06Z): its note chain claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE
  -> SEEN pytest line -> READY at/by/sha -> LANDED note sha/at, READY->LANDED latency,
  first-try or FIX rounds, its place in the wave252 sweep, then >=5 dated sources and a
  ranked fleet lesson (first = do first). Cite row ids + timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit chain (wave241 payload -> wave249 payload -> this
  file) instead of rebuilding the method. What is new here: (a) the fifteen allocated
  squashes form one consecutive parent chain with zero interleaves (parent..HEAD =
  exactly 15 commits, all allocated), unlike wave249's three interleaves; (b) one
  allocated READY second (git43, 01:30:19Z, sha `ad308ecca962`) is ordering-impossible —
  it predates that row's decoded filing (02:10:45Z) by 2426 s and is byte-identical to
  the predecessor wave's git43 relay, so it must be quarantined from every cohort
  statistic; (c) squash order = done order over all 15, and = READY order over the
  14 valid READY seconds; (d) git38's READY->done 837 s is within 1 s of the 14-seat
  valid median (838 s) purely by sweep arithmetic (617 s wait-to-first-squash + 47 s
  position + 173 s flip lag).
- DATA: (a) brief clocks (B): audited row SEEN+READY 02:30:09Z with no READY sha on the
  git38 allocation line (sha relayed only for git32 `8051b83c575f`, git39 `d3836a0ec7c1`,
  git40 `c259aaab0c7e`, git43 `ad308ecca962`), done 02:44:06Z; the other 14 allocations'
  done seconds and READY seconds tabled below; sweep done window 02:43:41Z-02:44:22Z;
  probes 02:47:23Z/02:49:52Z OPEN=0; scoped landed >=1140 cycle252; (b) measured in this
  clone (M): squash `9bb3b6e` (parent `c1b8516d` git47, tree `d5a8002f`, author ==
  committer, both 2026-12-12T21:41:13-05:00 = 2026-12-13T02:41:13Z, 1 file +271), blob
  `cbefb878e4ab` at `9bb3b6e` == blob at HEAD for the wave249 file (0-line diff, ancestor
  exit 0), exactly 1 `--all --grep` hit per allocated row (15 of 15 measured), payload
  READY sha `47c86731...` fatal to `git cat-file`, subject branch absent local and among
  147 remote-tracking refs (0 named `021038`); (c) code form: `burst/supervisor.py:537-538`
  SEEN-then-READY writers, `superleader/land_gate.py:110-143` `decide()`.
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave252 table for the 15 allocated seats with squash stamps, span differences and
  order identity, git43 quarantined; (4) chain decomposition (filed / READY / squash /
  done, shares named); (5) first-try bounded negative and the two-sha join graded as in
  wave249; (6) sources; (7) ranked lessons; (8) CHECK, freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E12 tiered, wave252 table
  (15 seats, orders identical over valid seconds, span difference -22 s), chain legs
  point-valued (1171 s / 664 s / 173 s; READY->done 837 s), FIX verdict bounded, git43
  anomaly quarantined with its -2426 s proof, dated sources >=5 inside thresholds,
  ranked conclusion (first = do first), only this studies file added, CHECK/freshness/
  suite measured below.

## Question

My fill20b row t_2612130210382f4e3e (the wave249 study payload) reached SEEN+READY at
02:30:09Z and flipped done at 02:44:06Z in the 02:43-02:44Z sweep. What does its note
chain prove, how long was READY->LANDED and where inside it did the wait sit, was it
first-try or FIX rounds, where did it sit in the 15-seat sweep, and what should the
fleet do first?

Answer in its own terms: READY->done is 837 s as a *point value* (this brief relays the
READY second exact, and git38's ordering is valid), split 664 s READY->squash (79.3%, of
which 617 s is wait for the sweep's first squash at 02:40:26Z and 47 s is position) +
173 s squash->done; 58.3% of filed->done (1171 s of 2008 s) is pre-READY whose
claim/work split is NIC; squash order, done order and (for the 14 valid relayed seconds)
READY order are the same order — git38 is 9 of 15 in all three, its 173 s lag sits in a
172-195 s band falling by span arithmetic (squash span 63 s, done span 41 s, difference
-22 s), and its 837 s READY->done is 1 s below the 14-seat valid median (838 s) because
its READY second is the median region's own; the one break in the relayed order is
git43, whose relayed READY second (01:30:19Z) predates its row's filing (02:10:45Z, D)
by 2426 s and is the previous wave's git43 second+sha verbatim, so it is excluded from
every cohort number below; and there is no FIX round in evidence — one squash names
the row (E8).

## Evidence table — audited row t_2612130210382f4e3e

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:10:38Z (row-id digits `261213021038`) | D | the row existed from that instant | when git38 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR/AGENT-PULSE leg | no carrier in this clone: board gitignored (`.gitignore:8`), `notes_of` drops `at` (`burst/supervisor.py:102-106`); this brief relays no claim second and no BURST/MIRROR/PULSE note for git38; subject branch `burst/t_2612130210382f4e3e` absent local and among 147 remote-tracking refs (0 named `021038`, measured) | NIC + B (absence) | the seat claimed it between filing and SEEN+READY, by construction | any 404/mirror/pulse leg; the claim/work split of the 1171 s pre-READY leg |
| E3 | SEEN + READY at / sha | 02:30:09Z exact (no `~`), no sha relayed on the git38 allocation line (sha relayed for git32/git39/git40/git43 of the 15) | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha `[:12]` at `:538`); a fused second is that code's normal shape, so READY->done is a point value | the READY sha from the brief; the builder tip's bytes (E4) |
| E4 | Builder commits | payload READY stanza (`studies/git38-wave249-landing-1212.md:265`, tier P): first-add sha `47c8673107b68a2e4a446cf285bf8cecb0d0da71`, "the commit that first added this file alone (one file +274 lines)" — but the landed squash carries +271 lines (E5, M), a 3-line P-vs-M discrepancy | P + M (absence) | at least one builder commit existed before READY and named itself in the payload | that sha's bytes or parentage: `git cat-file -t 47c86731...` is fatal in this clone, and no hub sha is relayed to join it against (E3) |
| E5 | Landed squash | `9bb3b6e795b84458d1e9899be98b817b6e265de5`, parent `c1b8516d4548` (git47), tree `d5a8002f`, author == committer, both 2026-12-12T21:41:13-05:00 = 2026-12-13T02:41:13Z, 1 file +271 -0 (`studies/git38-wave249-landing-1212.md`) | M | the row's payload, identity and single file; exactly one landing squash names this row id in `--all` | the builder head (lander-rewritten; the branch copy is gone) |
| E6 | LANDED note / done_at | squash `9bb3b6e`, at 02:44:06Z | B (+M for the squash) | the row left the seat at this instant; squash->done = 173 s | any hub note second beyond the relayed `done_at` |
| E7 | Landed equivalence | blob `cbefb878e4abe146fdc49aa953d3b5f0503c3386` at `9bb3b6e` == blob at HEAD for the wave249 file; `git diff 9bb3b6e..HEAD` on that file = 0 lines; ancestor exit 0 | M | the lander squashed exactly what the merged tree carried; nothing was lost after landing | equality against the builder sha's pre-squash bytes (NIC, E4) |
| E8 | First-try / FIX | exactly 1 squash in `--all` names the row; this brief relays no BURST and no FIX for git38; the gate holds on FIX-after-READY (`superleader/land_gate.py:110-143`, `decide()` at `:110`) | M + B | a bounded negative for a FIX round after READY and for a relayed BURST round before it | a hub FIX/BURST note with no git trace and no brief relay |
| E9 | Wave stream is one consecutive chain, plus the git43 anomaly | `git log 50e7c3a0..HEAD` (first allocated squash's parent `50e7c3a0` = git50-wave249, 2026-12-12T21:27:00-05:00 = 2026-12-13T02:27:00Z, 806 s before the first allocated squash) yields exactly 15 commits — the 15 allocated squashes, zero interleaves (M). Against that clean stream, git43's relayed READY 01:30:19Z + sha `ad308ecca962` predates its filing 02:10:45Z (D) by 2426 s and matches the predecessor wave's git43 line verbatim (`studies/git38-wave249-landing-1212.md:146`) | M + D + P | the allocated fifteen are the whole stream slice they sit in (positions are wave positions, not subset positions); git43's relayed second cannot be this row's READY and is quarantined (F6) | git43's true READY second (NIC; its squash/done legs are valid) |
| E10 | Payload internal clocks | wave249 payload freezes: HEAD committer 2026-12-13T02:16:05Z, wall freeze 2026-12-13T02:18:33Z (`studies/git38-wave249-landing-1212.md:24-30`, tier P) | P + B + M | READY 02:30:09Z is 696 s after the payload's wall freeze and squash 02:41:13Z is a further 664 s on: the payload's own clocks and the hub clocks are monotonic with this row's READY second between writing and landing | the builder's bench seconds inside 02:30:09Z (the SEEN note text is NIC, E2/E3) |
| E11 | Chain latencies | filed->READY 1171 s (19m31s); READY->squash 664 s (11m04s) = 617 s wait-to-first-squash + 47 s position; squash->done 173 s; READY->done 837 s (13m57s); filed->squash 1835 s; filed->done 2008 s (33m28s) | D + B + M | every leg is a point value (filed decoded, READY relayed exact, squash measured, done relayed); pre-READY share 58.3%, READY->squash share of READY->done 79.3% | the split of filed->READY into claim/work (NIC, E2) |
| E12 | Refill leg (this fill15 row) | done 02:44:06Z -> probe 02:47:23Z (197 s, OPEN=0) -> probe 2026-12-13T02:49:52Z (346 s after done, 149 s after probe 1, OPEN=0) -> this row filed 2026-12-13T02:52:38Z (D) = 512 s after done, 166 s after probe 2 | B + D | the fill15 wave was filed 166 s after the second identical OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave position — wave252 allocated seats (15 seats, one consecutive stream)

Tier M squash stamps read from this clone (converted from `-05:00`), tier B READY seconds
(15 relayed, 14 valid) and `done_at` from this brief, tier D filing where used. Latencies
are stdlib `datetime` arithmetic recomputed this run, never inherited. Squash order and
done order are identical over all fifteen; READY order over the 14 valid seconds is the
same order. Parent of each squash is the previous landing in the stream, allocated with
no exceptions (E9): git50 `50e7c3a0` -> git32 `358144af` -> git40 `b628616e` ->
git39 `cab2a425` -> git37 `f18e120a` -> git43 `01da13f9` -> git31 `fc3c9c83` ->
git41 `00e2b155` -> git47 `c1b8516d` -> git38 `9bb3b6e7` -> git44 `1982a010` ->
git45 `a7c4587a` -> git36 `c4e091a9` -> git48 `f6a58f52` -> git46 `fe98e10b` ->
git34 `fead2d08`. These fifteen are the allocated zeroed seats and, by E9, the complete
stream slice from git50's squash to HEAD — a stronger completeness claim than wave249
could make.

| Pos | Seat | Squash | Squash UTC (M) | READY (B) | done (B) | Lag s | READY->done s |
|---|---|---|---|---|---|---|---|
| 1 | git32 | `358144af5c93` | 02:40:26Z | 02:27:17Z sha `8051b83c575f` | 02:43:41Z | 195 | 984 |
| 2 | git40 | `b628616ee1d8` | 02:40:32Z | 02:27:39Z sha `c259aaab0c7e` | 02:43:45Z | 193 | 966 |
| 3 | git39 | `cab2a425bc78` | 02:40:37Z | 02:28:06Z sha `d3836a0ec7c1` | 02:43:50Z | 193 | 944 |
| 4 | git37 | `f18e120ab192` | 02:40:46Z | 02:29:14Z sha — | 02:43:53Z | 187 | 879 |
| 5 | git43 | `01da13f978eb` | 02:41:00Z | 01:30:19Z* sha `ad308ecca962`* | 02:43:55Z | 175 | 4416* |
| 6 | git31 | `fc3c9c837941` | 02:41:06Z | 02:29:48Z | 02:43:58Z | 172 | 850 |
| 7 | git41 | `00e2b1555411` | 02:41:09Z | 02:30:02Z | 02:44:01Z | 172 | 839 |
| 8 | git47 | `c1b8516d4548` | 02:41:11Z | 02:30:03Z | 02:44:04Z | 173 | 841 |
| 9 | git38 | `9bb3b6e795b8` | 02:41:13Z | 02:30:09Z | 02:44:06Z | 173 | 837 |
| 10 | git44 | `1982a010c60e` | 02:41:17Z | 02:30:30Z | 02:44:09Z | 172 | 819 |
| 11 | git45 | `a7c4587a90d3` | 02:41:19Z | 02:30:37Z | 02:44:11Z | 172 | 814 |
| 12 | git36 | `c4e091a9c9ca` | 02:41:21Z | 02:30:55Z | 02:44:14Z | 173 | 799 |
| 13 | git48 | `f6a58f522a28` | 02:41:23Z | 02:31:08Z | 02:44:16Z | 173 | 788 |
| 14 | git46 | `fe98e10b2bb5` | 02:41:27Z | 02:31:29Z | 02:44:20Z | 173 | 771 |
| 15 | git34 | `fead2d08ae95` | 02:41:29Z | 02:32:09Z | 02:44:22Z | 173 | 733 |

Derived wave numbers (all stdlib, this run): squash span **63 s**
(02:40:26Z-02:41:29Z), done span **41 s** (02:43:41Z-02:44:22Z), span difference (done
minus squash) **-22 s**; lags fall 195 s -> 172 s then sit at 172-173 s for seven of the
last eight positions (median 173 s over all 15). READY span over the 14 valid seconds is
**292 s** (02:27:17Z-02:32:09Z); including git43's relayed second it inflates to 3710 s,
a 12.7x distortion from one stale relay. READY->done over the 14 valid seats runs
733-984 s (median 838 s); READY->squash over the same 14 runs 560-789 s — because each is
(first-squash 02:40:26Z minus READY) plus its position offset. git38's 837 s sits 1 s
below that median because its READY second (02:30:09Z) is itself the median region's:
the wave's middle READY, middle squash and middle done are all git38's neighbours
(git47/git41 around it), not a seat-speed reading. *git43's READY->done 4416 s is
arithmetically correct from the relayed clocks and substantively void: its numerator
includes 2426 s before the row existed (E9/F6).

## Findings

**F1 — READY->done 837 s is a point value, and 79.3% of it sits before the squash.**
READY second (02:30:09Z, B exact), done second (02:44:06Z, B) and the squash stamp
(02:41:13Z, M) are all pinned and ordering-valid, so the split 664 s + 173 s is exact
arithmetic, not a bracket. Quoting the 173 s squash->done leg as "the landing wait"
would understate the post-READY leg by 664 s; quoting 837 s without the split would
hide that the wait is 617 s of sweep-start + 47 s of position (E11, wave table).

**F2 — Three orders coincide over valid seconds; the latency fall is span arithmetic.**
Squash order = done order over all 15, and = READY order over the 14 valid (no ties to
resolve this wave). The 984 s -> 733 s fall across positions 1-15 (valid) is the -22 s
span difference plus the 292 s READY span compressing into the stream, not seat speed.
git38 at position 9 of 15 in all three orders is the wave's centre by construction.

**F3 — The largest leg is pre-READY (58.3%), carrier-less in this clone.** Filed->done
is 2008 s; 1171 s elapsed before the SEEN+READY second, with no claim second and no
BURST-404/BRIEF-MIRROR/AGENT-PULSE leg relayed or present (E2). The payload's own wall
freeze (02:18:33Z, E10) proves at least the last 696 s of that leg is bench work after
writing began; the split before it stays NIC. A headline quoting only READY->done
(837 s, 41.7%) hides where this row's life actually went.

**F4 — The sha join is still the weak leg: 4 of 15 relayed, git38's payload sha absent,
and a 3-line count mismatch.** This brief relays a sha for git32/git39/git40/git43 and
not for git38, while the payload's own READY sha `47c86731...` is fatal to `git cat-file`
(E4) and its claimed "+274 lines" disagrees with the squash's +271 (M). The only provable
join is row id -> squash `9bb3b6e` (M). A reader joining by sha alone fails twice over;
joining by row id + squash succeeds. Relay-the-sha remains the cheapest fix in this
table and this brief shows it applied to 4 seats and not 11.

**F5 — First-try in the bounded sense: zero FIX rounds and zero BURST rounds in evidence.**
Exactly one squash names this row (E8), the gate's newest-READY rule means the landed
READY is the 02:30:09Z one with SEEN fused before it and no FIX after it in any relayed
evidence (`superleader/land_gate.py:110-143`), and this brief narrates no failure leg
for git38. "First-try in evidence, claim leg NIC" is provable; bare "first-try" is not
(E2).

**F6 — The git43 relay is ordering-impossible and must be quarantined before any cohort
statistic.** Its relayed READY second (01:30:19Z) + sha (`ad308ecca962`) is identical to
the predecessor wave's git43 line (`studies/git38-wave249-landing-1212.md:146`: SEEN+READY
01:30:19Z sha `ad308ecca962` for the row audited there) and predates this row's decoded
filing (02:10:45Z) by 2426 s (E9). Taken at face value it breaks READY order (position 1
in READY, 5 in squash/done), inflates the READY span 292 s -> 3710 s and puts a void
4416 s at the head of the READY->done distribution. Excluding it, all three orders
coincide exactly. A one-line decode check (READY >= filed) at brief-writing time would
have caught it; without the quarantine, every wave statistic that touches READY is
wrong by construction while looking precise.

## Ranked conclusion (first = do first)

Criteria, stated before ranking, each 1-5 (5 best): **C1** latency truth (does the rule
make a leg a point value or a tight bracket), **C2** replayability (a second reader
derives the same numbers from labelled clocks), **C3** cost (5 = a habit the fleet already
has), **C4** no invented data (brackets/tildes/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---|
| 1 | **Quote the span decomposition before any READY->done or lag comparison in a mass landing: wave252 squash span 63 s, done span 41 s (difference -22 s), lags 172-195 s; git38's 837 s = 617 s wait-to-first-squash + 47 s position + 173 s flip lag, and its orders coincide (squash = done = READY over 14 valid).** | 5 | 5 | 5 | 5 | **20** |
| 2 | **Quarantine ordering-impossible READY relays before cohort statistics: decode the row filing and drop any READY second before it (git43 here: -2426 s, previous wave's second+sha verbatim) from READY order, spans and medians, naming its true second NIC.** | 5 | 5 | 4 | 5 | **19** |
| 3 | **Relay the READY sha beside the second on every allocation line: this brief relays a sha for only 4 of 15 seats and none for git38, whose payload sha `47c86731...` is absent in-clone (and claims +274 lines against the squash's +271) — leaving row id + squash as the only join.** | 5 | 5 | 3 | 5 | **18** |
| 4 | **Stamp the pre-READY share beside READY->done (58.3% here, filed->READY 1171 s of 2008 s), and name its claim/BURST/mirror split NIC until a claim second is relayed.** | 5 | 4 | 5 | 4 | **18** |
| 5 | **Grade clean landings in the bounded form — "first-try in evidence, claim leg NIC" + squash/FIX counts in evidence — and state chain completeness from the parent..HEAD count (here exactly 15, zero interleaves), never bare "first-try" when the claim carrier is absent.** | 4 | 4 | 5 | 4 | **17** |

**Winner: rule 1 (20/20) — DO THIS FIRST: decompose every wave252 READY->done into
wait-to-first-squash + position + flip lag before comparing seats, because at span
difference -22 s with three coincident (valid) orders, git38's 837 s and 173 s lag are
sweep arithmetic, not seat readings.** Rule 2 lands next and is this wave's new lesson:
one stale relay (git43) silently corrupts every READY-touching cohort number until a
decode check quarantines it. Rule 3 restores the payload-to-hub sha join (4 of 15
relayed here). Rule 4 keeps the 58.3% pre-READY share visible. Rule 5 stops "first-try"
overstating a chain whose claim leg is not in the clone, and credits the verified
zero-interleave completeness.

## Sources (dated; reference date 2026-12-13)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | this row's fill15 brief (row t_261213025238934b96, cycle252): 15 allocations with done seconds (git38 SEEN+READY 02:30:09Z, done 02:44:06Z; sha relayed only for git32/git39/git40/git43), sweep done window 02:43:41Z-02:44:22Z, probes 02:47:23Z/02:49:52Z OPEN=0, scoped landed >=1140 (cycle252) | 2026-12-13 | tool (60d) | E2/E3/E6/E8/E12; wave table; F1-F3, F5, F6 |
| S2 | git replay this session at HEAD `fead2d08`: 15 allocated squashes (git38 `9bb3b6e795b84458d1e9899be98b817b6e265de5`, parent `c1b8516d4548`, tree `d5a8002f`, 1 file +271), parent `50e7c3a0` (git50) at 02:27:00Z, `50e7c3a0..HEAD` = exactly the 15 allocated (zero interleaves), blob `cbefb878e4ab` == HEAD blob, 0-line diff, ancestor exit 0, exactly 1 `--all --grep` hit per allocated row, payload sha `47c86731...` fatal, subject branch absent local/remote-tracking | 2026-12-13 | tool (60d) | E4/E5/E7/E8/E9; wave table; F1, F2, F4, F5, F6 |
| S3 | method: the audited row's own landed payload — `studies/git38-wave249-landing-1212.md` (squash `9bb3b6e`, 2026-12-13 UTC): header clocks lines 24-30, git43 predecessor line 146, READY stanza line 265 naming first-add sha `47c86731...` (+274 claimed) | 2026-12-13 | method (2y) | E4/E9/E10; F4, F6 |
| S4 | method: the seat chain before it — `studies/git38-wave241-landing-1212.md` (squash `95b3f32`, 2026-12-13 UTC) and the span-difference method at the previous wave — `studies/git38-wave249-landing-1212.md` (squash `9bb3b6e`, 2026-12-13 UTC) | 2026-12-13 | method (2y) | chain form; F2 |
| S5 | tool: BURST supervisor semantics — `burst/supervisor.py` (last touch `d5cdeba`, 2026-12-12): `notes_of` drops `at` :102-106, SEEN :537 / READY :538 writers (sha `[:12]` :538) | 2026-12-12 | tool (60d) | E2/E3; F3, F5 |
| S6 | tool: lander decision gate — `superleader/land_gate.py:110-143` `decide()` (last touch `2bc5454`, 2026-12-09): newest READY decides, SEEN before it, FIX after it holds, READY sha prefix-matches branch head | 2026-12-09 | tool (60d) | E8; F5 |
| S7 | method: READY->LANDED bounds discipline — `studies/ready-to-landed-latency-1210.md` and `studies/ready-to-landed-wait-1210.md` (2026-12-10 committer clock) | 2026-12-10 | method (2y) | E3/E11 classing; F1 bracket-to-point contrast |
| S8 | tool: study freshness checker (60d tool / 2y method thresholds) — `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | source classing; CHECK |
| S9 | proven math (any age, not counted): stdlib `datetime` arithmetic for every delta, span, share and median above | 2026-12-13 | proven math | E11/E12; wave table |

Dated tally: S1-S9 = 9 dated sources (S9 proven math not counted toward the 5), every
tool source inside the 60-day threshold at the 2026-12-13 reference date; no number above
rests on an invented timestamp.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-wave252-landing-1212.md` -> **23** (>= 5, Done-when 1; measured this session).
- Freshness: `python3 tools/study_freshness_check.py studies/git38-wave252-landing-1212.md` -> exit 0, `dated=17 oldest=2026-12-09 reference=2026-12-13`, no STALE line (measured this session).
- Full suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed** (exit 0, measured this session; this study adds one markdown file and changes no code, no test and no module).

## READY

READY: branch `burst/t_261213025238934b96`; sha `ad1830a0389c5cb827bdbd67549c3dc4ad192387` — the commit that first added this file alone (one file +286 lines). The brief CHECK, freshness tool and full-suite outputs go on the row note with the READY, per Done-when 3. CHECK output: brief CHECK **23** >= 5 required; freshness exit 0 `dated=17` no STALE; full suite **5093 passed, 4 skipped, 312 xfailed** (exit 0). A second commit on this row restates that sha with the measured outputs. The pre-existing `opencode.json` harness edit is left uncommitted and unstaged.

## FILES

- studies/git38-wave252-landing-1212.md (new; the only file this row adds). The
  `opencode.json` modification is a pre-existing harness edit present before this row's
  first edit, left uncommitted (never staged by this row).
