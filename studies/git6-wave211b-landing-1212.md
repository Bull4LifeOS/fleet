# The 18:28Z wave against the git clock: git6's last three landed rows squashed at 11:55:18Z / 15:10:51Z / 16:55:43Z — none of them in the labeled wave; builder-side proof measured alive at 16:44Z, unreachable by this freeze; queue leg = 97.59% of filed→landing where both clocks exist

Slug: `studies/git6-wave211b-landing-1212.md` · Study date: 2026-12-12 · Seat: git6 ·
This row: `t_2612121836135f1d75` (SL-GOAL fill1e / cycle-211b replacement; row-id stamp
2026-12-12T18:36:13Z, decoded this session).

FILES: `studies/git6-wave211b-landing-1212.md` (new; the only file this row adds).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, re-read 2026-12-12; the diff is the harness
model/provider block, no secret literal — the apiKey line stays `{env:OC_KEY}`). It is not
this row's work, stays unstaged, and is never committed by this row; the same scope note
and the same in-tree precedent as `studies/git6-wave176-landing-1212.md:7-11` (2026-12-12)
and `studies/git16-wave204b-landing-1212.md:36-40` (2026-12-12).

## Freeze times, each named on the line that uses it

- Brief-stated (tier B, this row's fill1e brief): the landing wave 2026-12-12T18:28Z; the
  leader recount 2026-12-12T18:34Z (OPEN=0 for seat git6); context rows (BURST mirror-404
  claimed-stuck, HELP7-released pickup in progress, scoped landed >=920 cycle211).
- Git-measured (tier M, `git log --all`/`git show` this session, committer stamps converted
  from `-05:00` to UTC): git6's last three landed squashes 2026-12-12T11:55:18Z, then
  2026-12-12T15:10:51Z, then 2026-12-12T16:55:43Z; the pre-wave commit supply for the
  18:28Z window 18:25:16Z-18:25:25Z; the next commit batch 18:40:01Z.
- This study's wall-clock freeze: 2026-12-12T21:10:00Z (`date -u` measured this session;
  used only for the builder-object liveness probe below).
- Base repo state in this worktree at this study's measurements: HEAD `6f0e39b`, committer
  2026-12-12T20:40:25Z, equal to local `main` before this row's commits (tier M). The board
  is not in this clone (`.gitignore:8` excludes
  `.superleader/`; `ls .superleader` -> absent, tier M), so no board clock is recomputed
  and no hub-side second is invented.

## Stand-down (Done-when 0), measured before the first write

- `test -e studies/git6-wave211b-landing-1212.md` -> absent; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave211b-landing-1212.md` ->
  exit 2 on the missing file (red first, 2026-12-12).
- `ls studies/ | grep -c wave211b` -> 0; `git log --all -- studies/git6-wave211b-landing-1212.md` -> 0 commits; `grep -rln "wave211\|211b" studies/` -> no
  hit. No row landed this slug first, so nothing is stood down and this file proceeds.
- Slug hygiene per the brief's EXISTING rule: the seat's existing six slugs
  (`git6-wave-landing-1212.md`, `git6-wave27b-...`, `git6-wave33-...`, `git6-wave35-...`,
  `git6-wave38-lastflip-...`, `git6-wave176-landing-1212.md`) are all different wave
  numbers; `wave211b` is new (measured `ls studies/ | grep git6`, 2026-12-12).
- Mirror-404 condition: this row's brief arrived readable end-to-end this session, so the
  BURST claimed-stuck condition ("wait for BRIEF-MIRROR or a leader slice — do not rebuild
  the brief") does not apply and this row proceeds.

## STUDY note (FIRST-GO, 5 parts, before the first edit to this file)

- **ASKS:** Audit seat git6's last three landed rows — `t_261212095436573e2a` (SL-X I-s03
  re-anchor), `t_261212120248733824` (SL-PLAN round 36, areas A B) and
  `t_261212120209babea2` (SL-GOAL study git6-wave176, fill8; the brief names it "if
  landed" — it is: commit `bc0c48d` is on main) — on labelled clocks: each row's note
  chain (claim/SEEN -> READY at/by/sha -> LANDED note sha/at as far as in-repo evidence
  carries it), READY->LANDED latency, first-try vs FIX-rounds, payload persistence, and
  what the brief's wave frame ("zeroed by the 18:28Z landing wave", recount 18:34Z
  OPEN=0) proves against the git clock; then >=5 dated sources and a ranked fleet lesson
  (first = do first). Deliverable: this one studies file only.
- **BEST:** Extend the same-seat and same-method precedents, rebuild nothing (K12). The
  tier discipline M/B/D/NIC, the row-id keyed chain table, the landed-blob citation rule
  and the "recount is post-wave" grade come from `studies/git6-wave176-landing-1212.md`
  (2026-12-12) and `studies/git16-wave204b-landing-1212.md` (2026-12-12); the builder-head
  liveness idea comes from `studies/git2-wave208-landing-1212.md` (2026-12-12; a READY sha
  provable at both ends). The gaps only this file fills: (a) the brief credits the 18:28Z
  wave with zeroing a seat whose newest commit is 1h32m17s older than that wave — measured,
  not argued; (b) the builder-side proof for `t_261212120209babea2` was measured alive by
  a sibling study on 2026-12-12 and is unreachable at this freeze — a measured decay of
  the evidence, not a restatement; (c) an interval slip inside the seat's own prior study
  (its stamps give 7242s where the file prints 3642s), re-measured and corrected here;
  (d) no in-tree study covers the 18:28Z wave at all (grep "18:28"/"wave211"/"211b" over
  `studies/` -> no hit, 2026-12-12).
- **DATA:** Measured 2026-12-12 in this clone at HEAD `6f0e39b` (freeze 21:10:00Z). The
  three landed squashes resolve and are first-parent ancestors of HEAD, each the only
  commit in `--all` carrying its row id: `73d0822` (row `t_261212095436573e2a`, committer
  11:55:18Z, +2/-2 `skills/superleader/references/delegation-briefs.md`, blob
  `5a5757c`->`9c775fb`, HEAD blob `48cf947`), `0e2d52c` (row `t_261212120248733824`,
  committer 15:10:51Z, +43 `docs/next_rows/A-c12-zero-price-one-command.md`, file deleted
  by Feed `acc9bbc` at 15:15:31Z), `bc0c48d` (row `t_261212120209babea2`, committer
  16:55:43Z, +344 `studies/git6-wave176-landing-1212.md`, blob `2995f5e` byte-identical
  at HEAD). Builder-side pair for `t_261212120209babea2` (`876a2e4` 16:44:01Z 342/0,
  `d2d398e` 16:44:15Z 5/3, author+committer `git6`) is a dated relay via
  `studies/git3-wave191-landing-1212.md:317` and is **not** a valid object in this clone
  now (`git cat-file -t` fatal for both, measured this session); no ref contains it.
  Hub note seconds (claim/SEEN/READY/FIX) are NIC: `notes_of` drops `at`
  (`burst/supervisor.py:102-105`), `.superleader/` is gitignored and absent, and the
  hosted board answers 401 without the supervisor token (relayed by
  `studies/git2-wave208-landing-1212.md`, 2026-12-12). All arithmetic below was computed
  with `datetime` this session from the stamps on the same line.
- **PLAN:** (1) stand-down checks and the brief CHECK red first; (2) replay each of the
  three commits (sha, subject, author/committer, numstat, blob, row-id uniqueness across
  `--all`) and decode each row-id filing instant; (3) grade every note-chain leg
  M/B/D/NIC; (4) chain arithmetic on disjoint legs, correcting the prior study's slip;
  (5) replay the 18:28Z window on the git clock and the wave-204b burst position of
  `bc0c48d`; (6) probe builder-object liveness and grade payload persistence per row;
  (7) ranked conclusion, winner first, with its first executable step; (8) hand the brief
  CHECK, the freshness tool and the full suite to the checker sub-agent and record the
  outputs below.
- **DONE-10/10:** evidence table carrying each audited row id, a tier per timestamp and
  its LANDED sha; the wave-frame question answered on the git clock with a measured
  negative; READY->LANDED reported only as a code-ordered bound (one row) or NIC (two
  rows) — no point READY second anywhere; the interval correction carried with both the
  wrong and the measured value; builder-object decay measured at both ends; payload
  persistence graded per row; >=5 dated sources inside thresholds (freshness exit 0);
  ranked conclusion with the winner first; `git status` shows this one studies file as the
  only path this row adds (the pre-existing `opencode.json` edit excluded); full
  `python3 -m pytest -q` green with its last line on the RESULT line.

## Question

The brief says git6 "reached OPEN=0 (leader recount 18:34Z: OPEN=0) after its rows landed"
and titles the row "one study for git6 zeroed by the 18:28Z landing wave". This audit asks
what the git clock says about that sentence: which rows are git6's last three landed rows,
when did each leg of each chain happen (and which legs are permanently hub-side), is any
of git6's landing inside the 18:28Z wave, was each row first-try, what survived of each
payload and of the builder-side proof — and what should the next fill do first.

## Evidence boundary

- **M (measured in git/code this session, 2026-12-12):** every commit sha, subject,
  author/committer stamp, numstat, blob hash, row-id uniqueness scan across `--all`,
  window commit listings, the builder-object `cat-file` probe, ref scans, blob equality at
  HEAD, `.superleader/` absence, and all lags/gaps/shares computed with `datetime`.
- **B (brief/hub-stated 2026-12-12, not re-measurable in clone):** the 18:28Z wave time,
  the 18:34Z recount OPEN=0, the other-open-rows context, and the one relayed hub flip
  second (2026-12-12T11:58:17Z for `t_261212095436573e2a`, via
  `studies/git6-wave176-landing-1212.md`, tier B in that file).
- **D (decoded/derived this session):** filing instants from row-id digits (convention
  `tests/test_fill23_claim_to_land_1210.py:147-149`, validated 2026-12-10); interval
  subtraction on one labelled clock; the queue share; burst positions; the inference that
  the 18:28Z window's commit supply is the three 18:25:16-25Z squashes.
- **NIC (not in clone):** per-row claim/SEEN/READY/FIX seconds and authors; the hub flip
  seconds for `0e2d52c` and `bc0c48d`; the builder commits' current location; the row id
  filed by Feed `acc9bbc`; any builder squash for the three rows except the single landed
  squash each. Absence is reported, never filled in.

## Evidence table — the three landed rows' note chains, graded per leg

Tiers named per cell. "Landing squash" = the commit the lander put on main (author
`B4L Fleet <fleet@b4l.invalid>`, measured on all three).

| # | Row / chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file; row `t_2612121836135f1d75` | Absent at HEAD `6f0e39b` before writing; `git log --all -- <slug>` -> 0; brief CHECK exit 2 | M | No stand-down; the slug is new for this seat | Nothing hub-side |
| E1 | Row `t_261212095436573e2a` (SL-X I-s03 re-anchor) — filing | 2026-12-12T09:54:36Z (digits `261212095436` as YYMMDDHHMMSS UTC) | D | The row existed at that instant (encoding, 2026-12-10) | When git6 claimed it; any SEEN second |
| E2 | Claim / first SEEN note for E1's row | not in clone | NIC (form M: `superleader/land_gate.py:48-51`; `burst/supervisor.py:90-94` posts `by`+`note` only) | The gate leg the lander needed existed hub-side | That a checker saw the work before READY |
| E3 | READY note (`READY <branch> <sha>`, at/by) for E1's row | not in clone; no builder head reachable | NIC (form M: `superleader/land_gate.py:43-47,62-67,110`) | The READY must name the branch head (code) | Any READY second — no READY->LANDED point value exists for this row |
| E4 | Landed squash for E1's row — `73d08224e5c8f33cb033f657936db236e895033f`, committer 2026-12-12T11:55:18Z, parent `39f1f40bfd8e` (git39 wave-176 commit), 1 file +2/-2 (`delegation-briefs.md` blob `5a5757c` -> `9c775fb`) | 2026-12-12T11:55:18Z | M | Squash identity within clone reach; exactly one commit in `--all` names the row (`git log --all --grep=t_261212095436573e2a` -> 1) | Identity against the builder's head — none reachable |
| E5 | Hub LANDED flip for E1's row | 2026-12-12T11:58:17Z | B (relayed by `studies/git6-wave176-landing-1212.md:53-55,96`, which labels it tier B) | Wave position; the 179 s squash->flip leg below | Git identity — pairing rests on the row id in the subject, never on proximity |
| E6 | FIX rounds for E1's row | no FIX commit names the row in `--all` | NIC (rule M: `superleader/land_gate.py:54-59,134-137`; K05) | Bounded negative: one landed commit, no FIX commit | A per-row first-try PASS — hub FIX history is NIC |
| E7 | Row `t_261212120248733824` (SL-PLAN round 36, areas A B) — filing | 2026-12-12T12:02:48Z (digits `261212120248`) | D | The row existed at that instant; 39 s after E10's row id | Claim/SEEN/READY seconds |
| E8 | Landed squash for E7's row — `0e2d52cc6082e36edacccae9081a838b04c75fa6`, committer 2026-12-12T15:10:51Z, 5th of a contiguous 6-commit first-parent run 15:10:12Z-15:11:19Z (`c8bdb50`, `6f6ed79`, `8c049de`, `3aab4fe`, `0e2d52c`, `23d5c15`), 1 file +43 (`docs/next_rows/A-c12-zero-price-one-command.md`) | 2026-12-12T15:10:51Z | M (run replayed this session; the run's span also relayed B by `studies/git10-wave192-landing-1212.md:253`) | The plan work landed first-try-in-evidence; exactly one commit in `--all` names the row | The hub flip second (no brief in clone enumerates it); claim/SEEN/READY seconds |
| E9 | Payload of E7's row after landing | `acc9bbc` "Feed: 1 planned briefs filed as board rows, 0 dropped", committer 2026-12-12T15:15:31Z, deletes the exact path | M (deletion); NIC (filed row id) | The brief was consumed 280 s (4m40s) after its plan squash — the feeder contract working, not a lost landing | Which row the Feed filed (board fact, not in git — same non-attributability as `studies/git16-wave204b-landing-1212.md` E7) |
| E10 | Row `t_261212120209babea2` (SL-GOAL study git6-wave176, fill8) — filing | 2026-12-12T12:02:09Z (digits `261212120209`) | D | The fill8 study row existed at that instant, 39 s before E7's plan row | Claim/SEEN/READY seconds |
| E11 | Landed squash for E10's row — `bc0c48da7ab8bc5c93d54e10c9ddc78fdfe72b55`, committer 2026-12-12T16:55:43Z, 6th of 12 in the wave-204b burst 16:55:00Z-16:56:19Z, 1 file +344 (`studies/git6-wave176-landing-1212.md`, blob `2995f5e`) | 2026-12-12T16:55:43Z | M | git6's newest landing on the git clock; the payload is byte-identical at HEAD (`git rev-parse bc0c48d:<path> HEAD:<path>` -> equal `2995f5e`); exactly one commit in `--all` names the row | The hub flip second (its own brief enumerated the 11:58Z wave's other rows, not this one; `studies/git43-wave204-landing-1212.md:202` refuses to infer the ten unallocated flips, and so does this study) |
| E12 | Builder-side commits for E10's row | `876a2e4` (2026-12-12T16:44:01Z, +342/0) and `d2d398e` (2026-12-12T16:44:15Z, +5/-3), author+committer `git6`, row id in both subjects — measured after the 16:39:12Z freeze of `studies/git3-wave191-landing-1212.md` | B (relay, dated 2026-12-12) for the measurement; **M for the decay**: `git cat-file -t 876a2e4` and `git cat-file -t d2d398e` both fatal ("Not a valid object name") at this study's freeze; `git for-each-ref` has no ref for the row; `git log --all --author=git6` holds no 2026-12-12 pair | The builder proof existed and is now unreachable: `superleader/branch_prune.py:3-9` deletes a branch once merged into main, and its objects become unreachable and are collected once no ref reaches them | The builder tree's bytes (gone): equivalence stops at line arithmetic 342 + 5 - 3 = 344 = the landed insertion count (D on B), never byte-verified |
| E13 | Note chain of this study row `t_2612121836135f1d75` | Filed 2026-12-12T18:36:13Z (D); branch `burst/t_2612121836135f1d75` (M); claim/SEEN notes NIC at freeze; READY line written at the end of this row (branch + sha + CHECK output) | D + M + NIC | The fill row's own chain starts 133 s after the 18:34Z recount that zeroed the seat (D) | Anything hub-side until the supervisor posts and the lander lands |
| E14 | The 18:28Z wave on the git clock | The only first-parent commits of `main` between Feed `49c87df` (18:15:59Z) and the 18:40Z batch are three squashes: `bff89f7` 18:25:16Z (git4, row `t_261212174800106a98`), `75a783e` 18:25:20Z (git12, row `t_261212181554745123`, SL-A A-c12), `7727d41` 18:25:25Z (git2, row `t_261212174758483dd6`); a 876 s (14m36s) commit silence follows (18:25:25Z -> 18:40:01Z) | M | The window's commit supply is those three squashes, none of them git6 | Their flip seconds — not in this brief (NIC) and not inferred here |
| E15 | git6 seat activity in the 18:28Z window | `git log --all --grep="burst agent git6"` -> newest commit 16:55:43Z; no git6-named commit anywhere in 18:20Z-18:40Z | M | The seat has no landing in the labeled wave; its newest squash precedes the wave by 5537 s (1h32m17s) (D) | That no hub-side event touched the seat — only that no git6 commit exists in the window |
| E16 | Wave-204b burst composition (E11's landing context) | 12 commits 16:55:00Z-16:56:19Z (79 s span, M): 10 SL-GOAL study rows (fills 2/4/8/12/16/18) + 2 SL-PLAN round-37 rows (git22 areas A B, git16 areas I); `bc0c48d` is 6th of 12 | M (list replayed this session; same 12 as `studies/git16-wave204b-landing-1212.md:232-238`) | `bc0c48d` is git6's seat share of that burst — a fill8 study row squashed 4h53m34s after it was filed | Any flip second for `bc0c48d` itself |

## Chain arithmetic (D, computed this session on labelled legs)

| Row | Filed (D) -> squash (M) | Squash (M) -> flip (B where relayed) | Filed -> flip | Queue share of filed->flip | READY->LANDED |
|---|---|---|---|---|---|
| `t_261212095436573e2a` | 7242 s (2h00m42s) | 179 s (2m59s) | 7421 s (2h03m41s) | 97.59 % | **bound only**: 0 s <= x <= 179 s, because the READY must name the branch head (`superleader/land_gate.py:139-147`) so it is posted at or after the commit it names and before the flip; the point second is NIC |
| `t_261212120248733824` | 11283 s (3h08m03s) | NIC | NIC | NIC | NIC |
| `t_261212120209babea2` | 17614 s (4h53m34s) | NIC | NIC | NIC | NIC |

**Correction carried (S07/S01 discipline, never silent):**
`studies/git6-wave176-landing-1212.md:130-132` (2026-12-12) prints "filing (D, 09:54:36Z)
-> landed squash (M, 11:55:18Z) = 3642 s (1h00m42s)". Its own two stamps subtract to
**7242 s (2h00m42s)** — the printed value is 3600 s (exactly 1 h) short, a timezone-class
slip. Its other two intervals on the same lines (filing->flip 7421 s; squash->flip 179 s)
recompute correct this session. The correction matters: the queue share of filed->flip is
97.59 %, not 49.08 %, and 97.59 % is what puts this row inside the fleet band
(`studies/git16-wave204b-landing-1212.md:187-189` measures 97.11 % for its subject; the
landing leg is small and steady across every measured wave: 138-185 s on the wave-176
eight-commit chain, 171-234 s median 194 s on the wave-175 apply band per
`studies/git10-wave192-landing-1212.md:240-241`, 138 s dwell on the wave-208 six-row wave
per `studies/git2-wave208-landing-1212.md:6-9`). This study keys every later number to the
corrected value and names the slip wherever the old one is quoted.

## The 18:28Z wave against the git clock — what "zeroed git6" can and cannot mean

Measured (M, this session, `--all` and first-parent `main`): no commit naming seat git6
exists after 2026-12-12T16:55:43Z; the pre-wave commit supply for the 18:28Z window is the
three squashes of E14 (git4, git12, git2, 18:25:16Z-18:25:25Z); a 876 s commit silence
follows. Derived (D): `bc0c48d` — git6's newest landing — precedes the brief-stated wave by
5537 s (1h32m17s) and the 18:34Z recount by 5897 s (1h38m17s).

So on the git clock, the sentence "zeroed by the 18:28Z landing wave" cannot be a landing
claim for seat git6: the wave's commit set contains no git6 row, and the seat's last landed
row was filed 12:02:09Z and squashed 4h53m34s later inside the 16:55Z-16:56Z burst. The
18:34Z OPEN=0 recount (B) is a **post-hoc snapshot** of rows that had already landed — the
same grade `studies/git16-wave204b-landing-1212.md` finding 9 gives its own recount
("the recount cannot be credited with the wave") and the same composition-not-service
reading `studies/git2-wave208-landing-1212.md:6-9` applies to its wave. If a hub dump later
shows `bc0c48d` flipping inside 18:28Z, that would make it a queue-tail flip (92 minutes
after its squash, far outside every measured 117-234 s band) — the squash stamp (M) and the
no-git6-commit-in-window negative (M) would not move. This study does not infer the flip.

One more label trap, measured: the wave number inside a study row's title names the wave
its **payload audits**, not the wave it landed in. `bc0c48d`'s subject says "study
git6-**wave176**-landing-1212" — wave 176 is the 11:58Z wave audited by its payload — while
the row itself squashed at 16:55:43Z in the wave-204b burst. The same applies to this row's
slug (`wave211b`, B) versus the git clock. Both labels are cited as labels, never as
timestamps.

## Payload persistence, graded per row (M)

- `t_261212120209babea2` (bc0c48d): the study file is byte-identical at HEAD (blob
  `2995f5e` at both `bc0c48d` and HEAD) — **persistent**; a HEAD read of the payload is
  evidence about this row.
- `t_261212095436573e2a` (73d0822): the landed blob `9c775fb` was superseded in place
  twice after landing (`43a2505` at 2026-12-12T12:40:05Z, then `ffdeb99` at
  2026-12-12T19:55:05Z; HEAD blob `48cf947`); the path has 26 commits in `--all` —
  **transient-superseded**; a HEAD read is evidence about `ffdeb99`'s row, and only
  `git show 73d0822:<path>` is evidence about this row (the rule stated by
  `studies/git6-wave176-landing-1212.md` finding 2, now with a second supersession since
  that file froze).
- `t_261212120248733824` (0e2d52c): the planned brief file was deleted 280 s after the
  squash by Feed `acc9bbc` — **consumed by the feeder**, by design
  (`docs/next_rows/README.md` feeder contract); the filed row id is NIC. Its lane kept
  draining afterwards: 18 `A-c12` commits exist in `--all` across seats git1/git2/git3/git9/
  git12 spanning 2026-12-12T01:40:17Z-18:25:20Z (16h45m03s, M), and the middle commit of
  the 18:28Z window's supply (E14) is one of them.

## Findings

1. **None of git6's last three landed rows is inside the labeled 18:28Z wave (M).** The
   window's commit supply is three squashes by git4/git12/git2 (E14); no git6-named commit
   exists after 16:55:43Z (E15). "Zeroed by the 18:28Z landing wave" is therefore a
   recount snapshot, not a landing claim, for this seat — the seat's newest landed row
   squashed 5537 s before the wave (D). Wave credit must be keyed by row id on the git
   clock, never carried by a seat-level sentence.
2. **The landing leg is small and steady; the queue leg is the latency.** For the one row
   with both clocks, filed->squash 7242 s against squash->flip 179 s — the queue is 97.59 %
   of filed->flip, and the other two rows' filed->squash legs are 11283 s and 17614 s (D).
   Every measured wave band lands inside 117-234 s. If a seat sits at OPEN=0, the lever is
   before the squash (claim, build, land-queue), and those seconds are exactly the hub-side
   legs this clone cannot see (NIC).
3. **The seat's own prior study carries a 3600 s interval slip, corrected here.** E4/E5's
   two stamps subtract to 7242 s where `studies/git6-wave176-landing-1212.md:130-132`
   prints 3642 s; the correction moves the queue share from 49.08 % to 97.59 % and puts the
   row in the fleet band. Both values are quoted; neither is silently dropped.
4. **The builder-side proof for `t_261212120209babea2` had a lifetime and is now gone (M at
   both ends).** A sibling study measured the builder pair alive on 2026-12-12 after its
   16:39:12Z freeze (B relay, E12); at this study's freeze (`21:10:00Z`, 15945 s /
   4h25m45s after `d2d398e`) both objects are invalid and unreachable, because the merged
   branch is pruned (`superleader/branch_prune.py:3-9`). Any audit that wants builder
   identity or READY-sha equivalence must read it while the branch lives; the durable
   record is the squash, and equivalence now stops at 342 + 5 - 3 = 344 lines (D on B).
5. **All three rows are first-try-in-evidence, and READY->LANDED has no point value in this
   clone (M negatives + NIC).** Exactly one `--all` commit names each row id; no FIX commit
   names any of them; the note seconds are structurally absent (`notes_of` drops `at`,
   `burst/supervisor.py:102-105`; `.superleader/` gitignored and absent; hosted board 401
   per `studies/git2-wave208-landing-1212.md`). The only latency statement this file makes
   is the code-ordered bound 0 s <= READY->LANDED <= 179 s for `t_261212095436573e2a`.
6. **Payload persistence splits three ways, so "the payload is at HEAD" is never a grade (M).**
   Persistent (bc0c48d's blob `2995f5e` at both ends), transient-superseded twice
   (73d0822's blob `9c775fb` -> `43a2505` -> `ffdeb99`, HEAD `48cf947`), consumed by feeder
   (0e2d52c's brief file, deleted 280 s after squash). Cite the landed blob sha or use
   `git show <sha>:<path>`; a HEAD read of a re-anchor lane attributes the newest row's work
   to yours.
7. **The plan->feed->build lane downstream of git6's round-36 brief is still draining.** 18
   A-c12 commits across five seats in 16h45m03s (M), including one inside the 18:28Z
   window's supply (E14). The round-36 row's own chain is clean (one commit, one file,
   consumed in 280 s); the fleet cost sits in the repeated lane, not in git6's row.
8. **The fill row's own chain carries the mechanism's signature.** This row id decodes
   2026-12-12T18:36:13Z (D), 133 s after the 18:34Z recount that found the seat at OPEN=0 —
   the fill exists because the seat was already zero, so this study row is the restoration
   of every-seat >=1 and not part of the wave it is named for (B).

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks separate
and named; EVID — decidable from row-id keyed stamps already in the repo; COST — mispriced
waves / mis-stated rows avoided on the next fill; REUSE — uses existing gates and tools,
builds no new module (K12).

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Row-id wave credit:** before any "zeroed by wave W" sentence, run `git log --all --grep="burst agent <seat>" --since/--until <W window>`; if the seat has no commit in W, write "OPEN=0 at the recount is a snapshot of landings before W" and name the seat's last landed row id + sha + committer stamp (winner) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. **Report the queue leg, bound the READY leg:** publish filed->squash as the measured latency and READY->LANDED only as a code-ordered bound while `notes_of` drops `at`; re-check every interval against the stamps on the same line (the 3642 s -> 7242 s case) | 5 | 5 | 4 | 5 | **19** |
| 3 | C. **Capture builder-side proof at flip time:** write the READY branch/sha/at/by and the builder head sha into a durable artefact in the same commit the lander squashes, because the branch is pruned at merge (`superleader/branch_prune.py:3-9`) and the objects decayed here within 4h25m45s of the builder commit | 5 | 4 | 4 | 4 | **17** |
| 4 | D. **REJECTED:** quote a point READY->LANDED for these rows; credit the 18:34Z recount with the 18:28Z wave; read a re-anchor payload from HEAD as if it were the landed row's blob; treat a study slug's wave number as the row's own landing time | 1 | 1 | 2 | 2 | **6** |

**Winner: A.** Findings 1 and 8 decide it: the brief's own sentence credits the 18:28Z wave
with a zeroing whose commit set contains no git6 row, and the fill row was filed 133 s
after the recount that proves the zeroing was already complete. A costs one grep per wave
sentence, needs no new module, and is the difference between a landing claim and a snapshot
claim — the exact evidence class the kit's exam checks refusal on. B follows as the
reporting discipline while the note seconds stay NIC; C closes the builder-head decay
measured in finding 4; D is refuted by findings 1, 4, 5 and 6.

### First executable step (follow-up builder row)

On the next fill study whose brief names a wave W and a seat S, before writing the title:
run `git log --all --grep="burst agent S" --since=<W start> --until=<W end>` and
`git log --all --pretty="%h %ad %s" --date=iso-strict` over the window. If S has no commit
in W, the title must read "OPEN=0 at <recount time> is a snapshot of landings before W" and
the evidence table must name S's last landed row id, its squash sha and its committer
stamp. Record each audited row as: row id | filed (D) | squash sha + committer (M) | flip
(B or NIC) | squash->flip point or READY->LANDED bound | payload grade
(persistent / transient-superseded / consumed) | verdict tier per cell. Checks: no point
READY second appears; every interval recomputes from the stamps on the same line; the brief
CHECK and the freshness checker pass on the file; the full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8,73-96`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill1e / cycle-211b brief — wave 2026-12-12T18:28Z, recount 2026-12-12T18:34Z OPEN=0, context rows, done-whens | 2026-12-12 | row `t_2612121836135f1d75` brief | tool (60 d) | E0/E14 frame; always labelled B |
| S2 | This session's git replay at HEAD `6f0e39b` — the three squashes, their parents, numstats, blob transitions, row-id uniqueness scans, window listings, builder-object probes, blob equality at HEAD | 2026-12-12 | `git log/show/rev-parse/cat-file/for-each-ref` this run | tool (60 d) | E4/E8/E11/E12/E14/E15/E16; Findings 1-8 |
| S3 | The fill8 study's own landed audit — chain, 179 s leg, transient payload, pin result, and the interval slip corrected here | 2026-12-12 | `studies/git6-wave176-landing-1212.md:53-55,96,130-132,180-196,294-312` | tool (60 d) | E1-E6; Findings 2, 3, 6 |
| S4 | Builder-pair measurement relay (post-freeze, author+committer `git6`) | 2026-12-12 | `studies/git3-wave191-landing-1212.md:214,317-320` | tool (60 d) | E12; Finding 4 |
| S5 | Same-burst precedent — the 12-commit wave-204b burst list, the 173-200 s lag band, the post-wave recount grade | 2026-12-12 | `studies/git16-wave204b-landing-1212.md:187-201,232-243` | tool (60 d) | E16; Findings 1, 2 |
| S6 | Refusal-to-infer precedent for unallocated burst flips | 2026-12-12 | `studies/git43-wave204-landing-1212.md:202` | tool (60 d) | E11/E14 flip discipline |
| S7 | The 15:10Z-15:11Z contiguous run containing git6's plan squash; wave-175 apply band 171-234 s median 194 s | 2026-12-12 | `studies/git10-wave192-landing-1212.md:240-258` | tool (60 d) | E8; Finding 2 |
| S8 | Board-absence probe (hosted 401; gitignored empty local board) and wave framing discipline | 2026-12-12 | `studies/git2-wave208-landing-1212.md:6-9,53-58` | tool (60 d) | E2/E3; Finding 5 |
| S9 | Note/gate code re-read this session | 2026-12-12 | `superleader/land_gate.py:43-67,110-150`; `burst/supervisor.py:90-105` | tool (60 d) | E2/E3/E6; Finding 5 |
| S10 | Branch lifecycle code — merged branches pruned, safe `-d` only | 2026-12-12 | `superleader/branch_prune.py:3-23` | tool (60 d) | E12; Finding 4 |
| S11 | Feed consumption replay (path deleted 280 s after the plan squash) | 2026-12-12 | `acc9bbc` (`git show --stat` this run) | tool (60 d) | E9; Finding 6 |
| S12 | A-c12 lane census (18 commits, five seats, 16h45m03s) | 2026-12-12 | `git log --all --grep="A-c12"` this run | tool (60 d) | Finding 7 |
| S13 | Row-id filing decode convention | 2026-12-10 | `tests/test_fill23_claim_to_land_1210.py:147-149` | method (2 y) | E1/E7/E10/E13 filing legs |
| S14 | Freshness rule for this file's own sources | 2026-12-10 | `tools/study_freshness_check.py:4-8,73-96` | tool (60 d) | source-age rule |

Dated sources inside their class: S1-S14 = 14. Proven math (flagged, any age, not counted):
interval subtraction on one labelled clock; queue share = queue leg / sum of disjoint legs
on the same row; burst position by first-parent order; line-consistency 342 + 5 - 3 = 344;
percent/sum on one clock.

## Risks and open questions

- **The two missing flip seconds stay NIC.** If a hub read later flips `0e2d52c` or
  `bc0c48d` inside 18:28Z, finding 1's wording moves from "no git6 landing in the wave" to
  "a queue-tail flip 92 minutes after its squash" — the squash stamps (M), the no-git6-
  commit-in-window negative (M) and the 18 A-c12 census (M) do not move.
- **The 18:28Z wave's composition is the pre-window commit supply, not a flip list.** The
  three rows' flip seconds are not in this brief; this study does not infer them (E14
  cites the same refusal as `studies/git43-wave204-landing-1212.md:202`).
- **The builder pair's apply path is not decidable in this clone.** The lander's squash on
  main (author `B4L Fleet`) and the pre-squash builder pair (author `git6`) are both
  measured facts; whether any intermediate mainline state existed is not reachable now.
  Both readings leave the squash as the durable record, which is what the audit grades.
- **`git3-wave191`'s builder measurement is a relay (B).** Re-measurement is impossible at
  this freeze (objects invalid); finding 4's decay claim is anchored on this session's own
  `cat-file` probe (M) and the relay only supplies the alive-side timestamp.
- **The 18:28Z label versus the wave-208 studies' own 17:43Z window.** The three squashes
  in E14 belong to rows whose payload studies label their audited wave 208; this study
  never equates the labels and quotes each as a label (B or slug), never as a timestamp.
- **`opencode.json` is pre-existing harness state** (modified in the worktree before this
  row). It stays unstaged and is excluded from this row's commit; the commit adds this
  studies file by explicit path, never `git add -A`.

## FILES

studies/git6-wave211b-landing-1212.md (new, this file only)

## Check lines

Filled after the checks run on this branch; each recorded number is the command's own
output, 2026-12-12:

- Brief CHECK (Done-when 1 floor): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-wave211b-landing-1212.md` -> 58 (exit 0; floor >= 5; re-read as the command's own output after the last edit to this file — the count tracks the file's dated lines).
- Freshness: `python3 tools/study_freshness_check.py studies/git6-wave211b-landing-1212.md` -> `dated=16 oldest=2026-12-10 reference=2026-12-12`, exit 0 (no stale source).
- Stand-down: `git log --all -- studies/git6-wave211b-landing-1212.md` -> 0 commits before
  this write (E0).
- Commit scope: `git status --porcelain` -> only this studies file added by this row; the
  pre-existing unstaged `opencode.json` edit excluded (Scope note).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 77.73s (0:01:17)` (exit 0, checker sub-agent re-run on this branch, 2026-12-12); re-confirmed green on the final commit state: `5093 passed, 4 skipped, 312 xfailed in 72.36s (0:01:12)`.

## READY line

READY burst/t_2612121836135f1d75 — sha `a2e7070f11bc31e375531b5d82557922c31270ad` names
the content commit carrying this study body and the CHECK lines above; the final commit
adds only the corrected counted lines (grep 58, the suite line) and this READY record. Per
Done-when 3 the branch, the sha and the CHECK output go on the row note with the READY:
branch `burst/t_2612121836135f1d75`; grep count 58 (exit 0); freshness exit 0
(`dated=16 oldest=2026-12-10 reference=2026-12-12`); full suite
`5093 passed, 4 skipped, 312 xfailed in 77.73s`.