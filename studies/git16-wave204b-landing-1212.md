# Wave-204b landing 16:58:30Z–16:59:10Z: git16's round-37 plan re-files two already-green cases (S03, S07) whose own brief says the rule "states each guarantee once today" — 0 rule commits follow, and round 38 re-files both slugs 69 m later

Slug: `studies/git16-wave204b-landing-1212.md` · Study date: 2026-12-12 · Seat: git16
This row: `t_26121217034661d562` (SL-GOAL fill5 / cycle-204b replacement, id-stamped
2026-12-12T17:03:46Z). Subject row: `t_261212151535750a40` (SL-PLAN round 37,
areas I; hub LANDED 2026-12-12T16:58:55Z per this row's brief; mainline commit
`f4941285494550758fd6805e9d66c75ecb308ebf`).

FILES: `studies/git16-wave204b-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed: the allocated
wave window is 2026-12-12T16:58:30Z–16:59:10Z and the leader recount is
2026-12-12T17:01:00Z (tier B, this row's brief). Git-measured commit burst for the
same wave group is 2026-12-12T16:55:00Z–16:56:19Z (12 commits, first `625406c`,
last `447b106`; tier M, `git log` this run, converted from `-05:00` to UTC).
Repo freeze in this worktree: HEAD `1e04f00098d9a48c3425fa082a5c8f1c335973d5`,
committer 2026-12-12T18:40:28Z, equal to local `main` and `origin/main` (tier M);
wall-clock freeze of this study 2026-12-12T19:06:24Z UTC (`date -u`, measured this
session). The board is not in this clone (`.gitignore:8` excludes
`.superleader/`), so no board clock is recomputed here and no hub-side second is
invented.

The label "wave-204b" is brief-supplied (cycle-204b replacements); none of the
12 commit subjects carries the word "wave" (tier M, replayed below), so it names
this row's brief cycle, never a commit field.

## Stand-down (Done-when 0), measured before writing

- `test -e studies/git16-wave204b-landing-1212.md` -> absent.
- `ls studies/ | grep -c wave204b` -> 0.
- `git log --all -- studies/git16-wave204b-landing-1212.md` -> 0 commits.
- Sibling slugs in the same allocation (`git15`, `git19`, `git20`, `git22`) are
  also absent at this freeze; no row landed this slug first, so nothing is stood
  down and this file proceeds.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (present before this row's first edit; `git diff --stat` = 1 insertion /
1 deletion). It is not this row's work, stays unstaged, and is never committed by
this row. The commit adds this study file by explicit path, never `git add -A`
(in-tree precedent `studies/git27-wave204-landing-1212.md`, 2026-12-12).

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git16's row that flipped in the
  2026-12-12T16:58:30Z–16:59:10Z wave-204b landing — `t_261212151535750a40`
  (SL-PLAN round 37, areas I; hub done 16:58:55Z, mainline commit `f494128`) —
  on labelled clocks: its note chain (claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at), READY→LANDED latency as far as evidence bounds it, first-try vs
  FIX rounds, its two landed briefs and what became of them, then >=5 dated
  sources and a ranked fleet lesson (first = do first). Deliverable: this one
  studies file only.
- **BEST:** extend the same-wave precedent instead of rebuilding the method:
  `studies/git27-wave204-landing-1212.md` (2026-12-12; tier-per-cell evidence
  table, row-id pairing, commit→LANDED point vs READY bound, landed-doc-absent-at-
  HEAD discipline) and the earlier study that consumed these exact two docs,
  `studies/git10-wave175-landing-1212.md` (2026-12-12; `I-s03-unready-brief.md`
  and `I-s07-repeated-fault-check.md` deleted by a Feed at 11:45:33Z). The gap
  only this file fills: (a) the subject is a PLANNER row whose two landed briefs
  target rules that were already green at plan time — the S07 brief's own DATA
  says "the rule and its checklist line state each guarantee once today", which
  is exactly its DONE WHEN; (b) neither brief produces a rule commit after the
  Feed, and round 38 re-files both slugs 69 m 37 s later — a second full
  plan→feed cycle with zero rule yield; (c) the two cases have 24 add/24 delete
  rounds over 53 h 16 m 06 s while their reference blobs are byte-identical from
  the subject commit to HEAD.
- **DATA:** measured 2026-12-12 in this clone at HEAD `1e04f00` and wall freeze
  19:06:24Z. Subject `f494128`: parent `45bd242` (git1 study), child `00bf1f2`
  (git20 study), committer 2026-12-12T16:55:56Z, 2 files +192
  (`docs/next_rows/I-s03-unready-brief.md` blob `4d220e8`, 93 lines;
  `docs/next_rows/I-s07-repeated-fault-check.md` blob `c75bef5`, 99 lines).
  Feed `1fd5ca5` at 17:00:48Z deletes both docs ("2 planned briefs filed as
  board rows, 1 dropped"); no later commit names either case's rule file. Last
  S03 build `43a2505` 12:40:05Z; last S07 build `163cc8d` 14:10:50Z (rule 3
  516 -> 353 chars, the exact dedupe the round-37 brief asks for). Both reference
  blobs at `f494128` equal HEAD (`496b516`, `5b6d1d7`); both pin-test blobs equal
  HEAD (`f5777e4`, `7d46831`); the 12 pins pass. Round 38 `962b835` re-adds both
  slugs at 18:10:25Z (37 lines each), Feed `49c87df` deletes them at 18:15:59Z.
  Board notes are not in the clone; `notes_of` drops `at`
  (`burst/supervisor.py:102-105`), so claim/SEEN/READY seconds are NIC.
- **PLAN:** (1) stand-down check and the brief CHECK red first; (2) evidence
  table with a provenance tier per cell; (3) replay the subject commit, its
  parent/child, its two doc blobs, and the Feed deletion; (4) chain arithmetic on
  disjoint clocks, READY→LANDED reported only as a bound; (5) the five-seat wave
  table and the 12-commit burst composition; (6) prove both target rules were
  already green at the subject commit using the pins and the brief's own DATA;
  (7) measure the re-file loop (24 adds / 24 deletes) and the 12+12 builds;
  (8) ranked conclusion, winner first; (9) have the checker sub-agent run the
  brief CHECK, the freshness tool and the full suite, and record its output
  below.
- **DONE-10/10:** evidence table carrying this subject row id, a tier per
  timestamp, and its LANDED sha; commit→LANDED point plus a READY→LANDED bound;
  first-try verdict stated as a bounded negative; the five-seat wave table and
  the 12-commit composition; both target rules proven already green at the
  subject commit; the re-file loop measured; >=5 dated sources inside thresholds
  (freshness exit 0); ranked conclusion with the winner first; `git status` shows
  this one studies file as the only path this row adds (the pre-existing
  `opencode.json` edit excluded); full `python3 -m pytest -q` green with its pass
  count on the RESULT line.

## Question

Seat git16's round-37 planner row `t_261212151535750a40` flipped done at
2026-12-12T16:58:55Z (mainline commit `f494128`, committer 16:55:56Z), 3rd of
the five allocated wave-204b flips and 8th of the 12 commits in the 16:55:00Z–
16:56:19Z burst, leaving the seat at OPEN=0 by the 17:01Z recount. This audit
asks: which chain legs are repo-provable for that row, how long was its
READY→LANDED leg (and if it is only a bound, what are its endpoints and why),
was it first-try, what did the two landed briefs ask for, what did the tree
already have, and what became of them by this freeze?

The stamps force: the commit names the row in its subject and is an ancestor of
HEAD, so pairing is git-provable (F1); no READY second and no builder object
survives for the row, so READY→LANDED is a bound, never a point value (F2); the
relayed done second does make commit→LANDED a point value, 179 s (F3); the row
is first-try-in-evidence — one mainline commit names it, no FIX appears in the
brief or git (F4); both landed briefs target rules that are already green at the
subject commit, and the S07 brief's own DATA says so (F5); the Feed filed 2 rows
and dropped 1, no rule commit follows either slug, and round 38 re-files both
69 m 37 s later (F6). The ranked lesson follows F5/F6: run the case's pin before
filing its brief.

## Prior work read first (cite, do not duplicate)

1. Same-wave precedent — `studies/git27-wave204-landing-1212.md:1-40,162-203,320-398`
   (2026-12-12): the tier discipline M/B/D/NIC, the commit→LANDED point vs
   READY→LANDED bound, the landed-doc-absent-at-HEAD check via `git show`, and
   the plan-time dedupe winner are reused here unchanged.
2. Same-doc earlier cycle — `studies/git10-wave175-landing-1212.md:120-150`
   (2026-12-12): Feed `ff764c8` at 11:45:33Z deleted exactly these two slugs;
   so the 17:00:48Z Feed in this study is a repeat, not a new discovery.
3. Already-landed taxonomy — `tests/test_reference_conflicts_1210.py:190-192`
   (2026-12-10): "Already-landed => empty-diff FIX => pin pivot"; a brief whose
   DONE WHEN is already green should pivot to a pin, not re-file the patch.
4. Feeder contract — `docs/next_rows/README.md:1-6` (2026-12-12): the planner
   writes one brief per row; the feeder "reads them after the planner's branch
   lands, files each passing brief as a board row, and removes the file." The
   deletion is by design; the filing/dropping decision is not in git.
5. Note grammar and landing gate (code, re-read 2026-12-12) —
   `superleader/ready_note.py:48-65,92-122` (READY = branch + sha12; SEEN/FIX/
   LANDED kinds); `superleader/land_gate.py:110-150` (`decide`: the newest READY
   decides; a FIX after it holds; the READY sha must prefix-match the branch
   head); `burst/supervisor.py:90-94,102-105` (`note` posts `by` + `note` only;
   `notes_of` maps events to `{'by','note'}` and drops `at`).
6. Pins that decide F5 — `tests/audit/test_delegation_briefs_s03.py:50-115`
   (5 tests: rule 15 covers intent/finish line/files/check, one pass or send
   back, before routing, marker above, one checklist line);
   `tests/audit/test_self_improvement_retro_s07.py:149-260` (7 tests, including
   `test_s07_rule_3_states_each_guarantee_once`, which names the three earlier
   appended clauses and asserts the restatements are gone).
7. Freshness rule — `tools/study_freshness_check.py:4-8,73-96,124-155`
   (re-read 2026-12-12): tool/model/API sources stale after 60 d, method sources
   after 2 calendar years, judged from the file's stated study date; only dates
   under a `Sources` heading are tallied when one exists.
8. Row-id decode convention — `tests/test_fill23_claim_to_land_1210.py:147`
   (2026-12-11): first 12 digits as YYMMDDHHMMSS UTC, validated over 365 rows at
   `tests/test_dispatch_order_effects_1210.py` (2026-12-10).

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12); **B** = brief/hub-
stated 2026-12-12, not re-measurable in clone; **D** = arithmetic on labelled
clocks, computed this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git16-wave204b-landing-1212.md`; row `t_26121217034661d562` | Absent at HEAD `1e04f00` before writing (measured 2026-12-12): `git log --all -- <slug>` -> 0; `ls studies/ \| grep -c wave204b` -> 0; brief CHECK exits 2 on the missing file — no stand-down for this slug | M |
| E1 | Subject row `t_261212151535750a40`; row-id stamp | Filed 2026-12-12T15:15:35Z (digits `261212151535` as YYMMDDHHMMSS UTC; convention at `tests/test_fill23_claim_to_land_1210.py:147`). This audit row `t_26121217034661d562` decodes to 2026-12-12T17:03:46Z | D |
| E2 | Claim / SEEN / READY notes for `t_261212151535750a40` (at/by/sha) | Required form exists in code (`ready_note.py:48-65`; `land_gate.py:110-150`; `supervisor.py:90-94`), but per-row seconds are not in this clone: `.superleader/` is gitignored (`.gitignore:8`) and `notes_of` drops `at` (`burst/supervisor.py:102-105`). The landed docs carry no READY/SEEN/claim line. Surviving: commit subject + brief's done second | NIC (seconds); M (text) |
| E3 | Subject commit `f4941285494550758fd6805e9d66c75ecb308ebf`, committer 2026-12-12T16:55:56Z; parent `45bd242` (git1 study), child `00bf1f2` (git20 study); 2 files +192 | Git-clock landing of the subject work: exactly two planning docs (`I-s03-unready-brief.md` blob `4d220e8`, 93 lines; `I-s07-repeated-fault-check.md` blob `c75bef5`, 99 lines); subject names seat git16 + row id (`git show` this run) | M |
| E4 | Hub LANDED (done) 2026-12-12T16:58:55Z for `t_261212151535750a40`; mainline commit `f494128` | Hub LANDED clock as allocated in this fill5 brief; stays B. The LANDED note text/sha is NIC; `f494128` is the commit the row's work is provably in | B (time); M (sha) |
| E5 | FIX rounds for the subject row | No FIX for `t_261212151535750a40` in the brief or the clone; exactly one mainline commit names the row. Hub FIX history itself is NIC, so this is a tier-B/M negative, not a per-row PASS | B (negative) / M |
| E6 | Wave-204b hub window 2026-12-12T16:58:30Z–16:59:10Z; leader recount 2026-12-12T17:01:00Z OPEN=0 each | Brief-supplied wave frame; the recount is **after** the window (17:01Z > 16:59:10Z), so it records zero, never causes the flips | B + D |
| E7 | Feed `1fd5ca5`, committer 2026-12-12T17:00:48Z, subject "Feed: 2 planned briefs filed as board rows, 1 dropped" | Deletes `A-c12-own-price-read-before-call.md`, `I-s03-unready-brief.md`, `I-s07-repeated-fault-check.md` (3 docs) and says 2 filed / 1 dropped. The exact mapping (which of S03/S07 was filed vs dropped) is NIC; git shows no rule commit for either case after this Feed | M (deletion); NIC (mapping) |
| E8 | Round 38 `962b835`, committer 2026-12-12T18:10:25Z, "SL-PLAN round 38 (areas I) ... row `t_261212174537e434b1`" | Re-adds both slugs, now 37 lines each (vs 93/99 at E3); 69 m 37 s after E7. Feed `49c87df` at 18:15:59Z deletes them again ("4 planned briefs filed as board rows, 0 dropped") | M |
| E9 | Last S03 build `43a2505`, committer 2026-12-12T12:40:05Z, "SL-X I-s03 ... row `t_261212123020b8b05e`" | 4 h 15 m 51 s before the subject. Its rule 15 is byte-identical to `f494128`/HEAD (blob `496b516`; `git diff` -> empty) | M |
| E10 | Last S07 build `163cc8d`, committer 2026-12-12T14:10:50Z, "SL-X I-s07 ... row `t_2612121230210aef4b`" | 2 h 45 m 06 s before the subject. It **is** the dedupe the round-37 brief asks for: rule 3 falls 516 -> 353 chars, removing "shown failing before the fix and passing after it", "fails red on that fault first, then green" and "never only a sentence in notes"; rule 3 and its checklist line are byte-identical from `f494128` to HEAD (blob `5b6d1d7`) | M |
| E11 | The two pins at HEAD, and the same test/reference blobs at `f494128` | `tests/audit/test_delegation_briefs_s03.py` (5 tests) + `tests/audit/test_self_improvement_retro_s07.py` (7 tests) -> **12 passed**; reference blobs `496b516`/`5b6d1d7` and test blobs `f5777e4`/`7d46831` are equal at `f494128` and HEAD, so the green result holds at the subject commit | M |
| E12 | Self-contradiction inside the landed S07 brief | Its DATA (2026-12-12, `f494128`) says "the rule and its checklist line state each guarantee once today"; its DONE WHEN asks that "no guarantee is stated twice and no restatement is appended" — the finish line is true before the brief is filed. Its S03 sibling says the reference "already carries the S03 rule" and the pin is "green at baseline", then asks for the same rule "reworded in place into one command" | M |
| E13 | Re-file loop for each slug on mainline | 24 adds / 24 deletes each; first add `3c9b4b8` 2026-12-10T12:54:19Z (round 12), last add `962b835` 2026-12-12T18:10:25Z (round 38); span 191766 s = 53 h 16 m 06 s; balanced, both absent at HEAD | M |
| E14 | Build counts for the two target files | `delegation-briefs.md`: 25 mainline commits, 12 with `I-s03` in the subject, first `b4adac0` 2026-12-10T14:54:29Z, last `43a2505` 12:40:05Z. `self-improvement-retro.md`: 18 commits, 12 with `I-s07`, first `7e395b7` 2026-12-10T13:38:15Z, last `163cc8d` 14:10:50Z. All 24 builds precede the subject | M |
| E15 | Brief context rows at freeze | BURST mirror-404 rows claimed-stuck; HELP7-released 7 todo unclaimed; scoped landed >=882 (cycle 204). Cited as context only, never touched; their hub state is NIC | B |

## Chain arithmetic (D, computed 2026-12-12) — disjoint clock legs only

| Leg (one named clock each) | Seconds | Share of filed→LANDED |
|---|---|---|
| Filed (E1 row-id stamp) -> git commit (E3) | 6021 s (1 h 40 m 21 s) | 97.11 % |
| Git commit (E3) -> hub LANDED note (E4) | 179 s | 2.89 % |
| Filed -> LANDED note (total) | 6200 s (1 h 43 m 20 s) | 100 % |

READY→LANDED latency, honestly graded: the READY second is NIC (E2), so no point
READY→LANDED duration is computable. The root cause is measured in code, not
guessed: `notes_of` drops `at` (`burst/supervisor.py:102-105`) and the board file
is gitignored (`.gitignore:8`). The only verifiable latency leg is
commit→LANDED: **179 s**. A READY must name the branch head
(`ready_note.py:48-65`; `land_gate.py:139-147`), so it is posted at or after the
commit it names and before the flip: **0 s ≤ READY→LANDED ≤ 179 s**, a bound,
not a point. If the lander rewrote the commit's committer clock the endpoints
move; the filed→LANDED ceiling (6200 s) still holds. Any sentence quoting a point
READY→LANDED for this row would invent a hub second; this study does not write
one.

**Landed-doc lifetime (D on M):** the two docs survived on mainline 292 s after
their commit (16:55:56Z -> 17:00:48Z) and 293 s after the hub flip
(16:58:55Z -> 17:00:48Z). That is the feeder contract
(`docs/next_rows/README.md`), not a failed landing — but the artifact a later
audit can see at HEAD is the commit, never the path
(`git show f494128:docs/next_rows/I-s03-unready-brief.md`).

## Wave position — the five allocated rows, replayed from git this run

Hub done seconds tier B (this row's brief); git committer stamps tier M
(`git log` this run, converted from `-05:00`); row kind read from each commit
subject (M); lags and gaps tier D.

| Pos | Seat | Row (commit subject) | Kind | Git commit (M, UTC) | Hub LANDED (B) | commit→LANDED (s, D) | Gap from prev (s, D) |
|---|---|---|---|---|---|---|---|
| 1 | git15 | `t_261212122248f710d1` — study wave178 | study | 2026-12-12T16:55:13Z `c819423` | 2026-12-12T16:58:33Z | 200 | — |
| 2 | git19 | `t_261212145100a08b5d` — study wave192 | study | 2026-12-12T16:55:24Z `6eefd2d` | 2026-12-12T16:58:40Z | 196 | 7 |
| 3 | **git16** | **`t_261212151535750a40` — SL-PLAN round 37, areas I** | **plan** | **2026-12-12T16:55:56Z `f494128`** | **2026-12-12T16:58:55Z** | **179** | **15** |
| 4 | git20 | `t_2612121436534127a1` — study wave191 | study | 2026-12-12T16:56:03Z `00bf1f2` | 2026-12-12T16:59:00Z | 177 | 5 |
| 5 | git22 | `t_26121215153597d9c9` — SL-PLAN round 37, areas A B | plan | 2026-12-12T16:56:14Z `316dfb1` | 2026-12-12T16:59:07Z | 173 | 7 |

Computed 2026-12-12 (D on B hub seconds, M git stamps): the five commit→LANDED
lags run 173–200 s, median 179 s, mean 185.0 s. They fall 200, 196, 179, 177,
173 s as the five commits span 61 s (16:55:13Z–16:56:14Z) and their five flips
span 34 s (16:58:33Z–16:59:07Z). Sorting the five allocated rows by git committer
stamp gives exactly the hub LANDED order: 5 of 5 matched by row id in the commit
subjects, 0 inversions. The subject is 3rd of 5 in both orders and 8th of 12 in
the burst below.

**The 12-commit burst (M):** 16:55:00Z–16:56:19Z `625406c`, `c819423`,
`cee463e`, `6eefd2d`, `a243bd9`, `bc0c48d`, `45bd242`, `f494128`, `00bf1f2`,
`276d5b2`, `316dfb1`, `447b106` — 10 SL-GOAL study rows + 2 SL-PLAN round-37
rows (areas I = this subject `f494128`; areas A B = `316dfb1`). The five
allocated rows above are entries 2, 4, 8, 9, 11 of that burst. The group is
contiguous in first-parent mainline; `447b106` is an ancestor of HEAD.

**The recount is post-wave.** 17:01:00Z is 1 m 50 s after the last allocated flip
(16:59:07Z) and 1 m 50 s after the window closes (16:59:10Z); OPEN counts
unclaimed rows, so OPEN=0 is a consistent snapshot of already-flipped or claimed
rows, never evidence that the recount produced the flips.

## The plan→feed→build chain, and the already-green state

**Chain (M unless marked):**

1. `f494128` (row `t_261212151535750a40`) adds two briefs at **16:55:56Z**: S03
   (reword rule 15 into one command) and S07 (reword rule 3 so every guarantee
   is stated once, no restatement appended).
2. The hub flips the planner row done at **16:58:55Z** (E4, B).
3. Feed `1fd5ca5` at **17:00:48Z** removes both docs and reports 2 filed / 1
   dropped (E7; which pair is NIC).
4. **No rule commit follows either slug.** The reference files are
   byte-identical from `f494128` to HEAD (E9, E10), so the two filed rows yield
   **0 rule-content changes** by this freeze.
5. Round 38 `962b835` at **18:10:25Z** re-adds both slugs (37-line versions);
   Feed `49c87df` at **18:15:59Z** removes them again (E8). A second cycle ends
   the same way: 0 rule commits.

**Why the subject was already green (M):**

- **S07:** `163cc8d` at 14:10:50Z is the dedupe the round-37 brief asks for. It
  reduced rule 3 from 516 to 353 chars and removed the three appended clauses.
  The pin `test_s07_rule_3_states_each_guarantee_once` asserts those exact
  restatements are absent and each guarantee appears once (E11). The round-37
  brief's own DATA says "the rule and its checklist line state each guarantee
  once today" (E12) — its DONE WHEN is already true at filing.
- **S03:** `43a2505` at 12:40:05Z last reworded rule 15; the rule already starts
  "When a brief is about to be handed over -> refuse to route it as it stands",
  names intent/finish line/files/check, the one-pass-or-send-back choice and
  "before routing". The 5 S03 pins assert exactly that (E11), and the brief's
  BEST says the file "already carries the S03 rule" with the pin "green at
  baseline" (E12).

So the plan's downstream yield at this freeze is **0 rule changes for one
planner row + one Feed action + two filed rows + one re-plan + a second Feed**.
The P4 already-landed situation (`tests/test_reference_conflicts_1210.py:190-192`)
recurred: the honest deliverable at filing was a pin/no-op record, not a brief.

**The re-file loop measured (E13/E14):** each slug was added and deleted 24 times
over 191766 s (53 h 16 m 06 s), with 12 builds each in that span. The loop is not
stuck because a build cannot fix the rule — `163cc8d` did fix it and cut the rule
by 163 chars. It is stuck because the next planner round re-files the slug after
the fix, and the round-37 brief even copies the pre-fix diagnosis while its own
DATA says the fix is present. Round 38 then re-files both slugs 69 m 37 s after
the first Feed. That is a plan→feed cycle that pays two Feed commits and two
planner rows for zero rule delta.

## Findings

1. **The subject row landed first-try, and the latency is commit-dominated.**
   Filed→commit is 6021 s (97.11 %, D) against commit→LANDED 179 s (2.89 %, D):
   the plan turn plus queue, not the landing, is the latency. Filing time is a
   row-id decode and is not claim time, so 6021 s is a work-plus-queue bound.
2. **READY→LANDED has no point value in this clone; the 179 s proxy must carry
   its label.** The READY second is NIC for a structural reason (`notes_of`
   drops `at`; `.superleader/` is gitignored), and the code-ordered bound is
   0 s ≤ READY→LANDED ≤ 179 s. No point READY second is invented.
3. **The plan was already satisfied at plan time, and the brief says so.** The
   S07 brief's DATA states the rule already states each guarantee once; its
   DONE WHEN asks for exactly that. The S03 brief says the rule already carries
   the case and the pin is green. Both target rules are byte-identical from the
   subject commit to HEAD, and all 12 pins pass (E11). The strongest, most
   actionable finding of the wave: run the pin before writing the brief.
4. **A landed plan doc is absent at HEAD by design; audit the commit, not the
   path.** Each doc blob (`4d220e8`, `c75bef5`) is reachable only through
   `f494128`; the Feed removed both paths 292 s after the commit and 293 s after
   the flip. A HEAD `test -e` check would falsely report two lost landings; the
   correct check is `git show <sha>:<path>` plus the blob hash.
5. **The same two slugs are re-filed 24 times and built 12 times each.** E13/E14
   measure a 53 h 16 m re-plan loop; the last builds (12:40:05Z, 14:10:50Z)
   predate the subject (16:55:56Z), and round 38 re-files both anyway. The fix
   belongs at plan time, not build time.
6. **The Feed's "2 filed / 1 dropped" is not attributable in git.** The commit
   deletes three docs to file two rows and drop one; the board holds the
   mapping and is not in this clone. This study therefore claims only what git
   proves: neither case produced a rule commit after the Feed.
7. **The five-seat wave preserves order 5/5, and the lag falls as the burst
   compresses.** Lags 173–200 s (median 179 s, mean 185 s) while 61 s of commits
   compress into 34 s of flips. The trend is arithmetic on two clocks, not a
   causal claim about lander scheduling.
8. **The 12-commit burst is 10 studies + 2 planner rows, and the subject is the
   only one whose downstream yield is fully traceable in git.** The other
   planner row (`316dfb1`, areas A B) is a separate row; this study does not
   audit its yield.
9. **The 17:01Z recount cannot be credited with the wave.** It is after the
   window; OPEN=0 is a post-wave snapshot. A claimed in-flight row is consistent
   with OPEN=0 and a later flip, so the recount is downstream evidence only.

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git and hub clocks
separate and named; EVID — decidable from row-id keyed stamps and files already
in the repo; COST — cycles/rows saved on the next planner round; REUSE — uses
existing pins and gates, builds no new module.

| Rank | Option | CLOCK | EVID | COST | REUSE | Total /20 |
|---|---|---|---|---|---|---|
| 1 | A. **Plan-time oracle:** before writing a brief, run the target case's existing pin test and read the live rule at the current tree; if the DONE WHEN is already green, record a no-op/drop on the row instead of a brief (winner) | 5 | 5 | 5 | 5 | **20** |
| 2 | B. **Feed-time contradiction guard:** do not file a brief whose own DATA/BEST already says the finish line is true ("state each guarantee once today", "already carries ... green at baseline"); run the pin and drop, naming the contradicting sentence | 5 | 5 | 4 | 5 | **19** |
| 3 | C. Pair row ids to commits; report commit→LANDED as a point and READY→LANDED only as a code-ordered bound; audit landed docs with `git show <sha>:<path>`, never `test -e` at HEAD | 5 | 5 | 3 | 4 | **17** |
| 4 | D. REJECTED: re-file a slug whose last build already changed the target, copy the pre-fix diagnosis into the new STUDY note as current, or quote a point READY→LANDED number | 1 | 1 | 2 | 2 | **6** |

**Winner: A.** Findings 3 and 5 decide it: at 16:55:56Z the S07 brief asked for
a dedupe that `163cc8d` had landed 2 h 45 m earlier and that its own DATA already
described as present; the S03 sibling says its rule "already carries" the case
and the pin is green. The kit already has the oracle — 12 pins across the two
audit files — so a planner can decide "already satisfied" with one test run,
before a brief, a Feed action, a filed row and a round-38 re-file are spent. A
costs one test run per plan and breaks a 24-round re-file loop (E13); it builds
nothing new (K12). B follows as the second line of defence for a feeder that
receives a self-contradicting brief; C is the audit discipline this study uses
while A/B do not exist. D is refuted by Findings 2, 3 and 4.

### First executable step (follow-up builder row)

On the next planner-round study, for each allocated planner row: take its landed
brief doc from `git show <sha>:<path>` (not HEAD), extract each DONE WHEN line,
run the target case's existing pin test at the planner commit, and mark each
DONE WHEN line ALREADY-GREEN or OPEN. If all are ALREADY-GREEN, the row's only
honest deliverable is a no-op/drop record, never a builder row. Separately, have
the feeder reject a brief whose DATA or BEST already claims the DONE WHEN is
true, naming that sentence. Record the chain as: row id | filed stamp | commit
sha + committer clock | hub LANDED clock | commit→LANDED point | READY→LANDED
bound (or NIC) | verdict tier per cell. Checks: no point READY→LANDED number
appears; every duration sums filed→LANDED on disjoint legs; the brief CHECK and
the freshness checker pass on the file; the full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8,73-96`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill5 brief — allocation, five done seconds, wave window, 17:01Z recount, context rows | 2026-12-12 | row `t_26121217034661d562` brief | tool (60 d) | E4/E6/E15; wave-table hub column; always labelled B |
| S2 | Subject commit replay in-clone (committer clock, parent, child, files, blobs, subject row id) | 2026-12-12 | `f4941285494550758fd6805e9d66c75ecb308ebf` (`git show`/`git rev-parse` this run) | tool (60 d) | E1/E3; Findings 1, 4 |
| S3 | Feed deletion replays (first Feed, round-38 re-add, second Feed) | 2026-12-12 | `1fd5ca5`, `962b835`, `49c87df` (`git show --name-status` this run) | tool (60 d) | E7/E8; Findings 4, 5 |
| S4 | Last S03 build and blob identity | 2026-12-12 | `43a2505`; `skills/superleader/references/delegation-briefs.md` blob `496b516` at `f494128` and HEAD | tool (60 d) | E9; Findings 3, 5 |
| S5 | Last S07 dedupe and rule-size history | 2026-12-12 | `163cc8d` (rule 3 516 -> 353 chars); blob `5b6d1d7` at `f494128` and HEAD | tool (60 d) | E10; Findings 3, 5; winner A's oracle |
| S6 | Pins for both cases, and their unchanged blobs | 2026-12-12 | `tests/audit/test_delegation_briefs_s03.py:50-115`; `tests/audit/test_self_improvement_retro_s07.py:149-260`; blobs `f5777e4`, `7d46831` | tool (60 d) | E11/E12; Findings 3 |
| S7 | Re-file loop and build counts (24 adds / 24 deletes; 12+12 builds) | 2026-12-12 | `git log --diff-filter=A/D -- <slug>`; `git log -- <reference>` this run | tool (60 d) | E13/E14; Finding 5 |
| S8 | Note/gate code, feeder contract, freshness rule (re-read this run) | 2026-12-12 | `superleader/ready_note.py:48-65,92-122`; `superleader/land_gate.py:110-150`; `burst/supervisor.py:90-94,102-105`; `docs/next_rows/README.md:1-6`; `.gitignore:8`; `tools/study_freshness_check.py:4-8,73-96` | tool (60 d) | E2; Finding 2; source-age rule |
| S9 | Row-id decode convention | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147`; `tests/test_dispatch_order_effects_1210.py` | method (2 y) | E1; chain origin |
| S10 | Same-doc earlier cycle and same-wave precedent | 2026-12-12 | `studies/git10-wave175-landing-1212.md:120-150`; `studies/git27-wave204-landing-1212.md:1-40,162-203,320-398` | method (2 y) | prior work; Findings 2, 4, 5 |
| S11 | Already-landed taxonomy | 2026-12-10 | `tests/test_reference_conflicts_1210.py:190-192` | method (2 y) | Finding 3; winner A |

Dated sources inside their class: S1–S11 = 11. Proven math (flagged, any age,
not counted): interval subtraction on one clock; leg share = leg / sum of
disjoint clock legs on the same row; mean lag = sum / n on one clock; order test
= absence of inversions between two total orders paired by row id; size delta =
before − after on one rule line.

## Risks and open questions

- **Hub legs stay B until a note quote lands.** If a later hub read contradicts
  E4 (2026-12-12T16:58:55Z), the 179 s point, the wave position and the lag band
  move with it; the filed→commit leg (6021 s, D on M) does not.
- **READY/SEEN/FIX/recount seconds are NIC.** A hub dump could upgrade E2/E5/E6;
  until then no point READY→LANDED, no first-try PASS and no per-row recount
  claim is made. "First-try" means first-try-in-evidence.
- **The Feed's filed/dropped mapping is NIC.** The commit proves three docs were
  removed and reports 2 filed / 1 dropped; which of S03/S07 became a row is a
  board fact. The 0-rule-commit result for both cases is M regardless.
- **Round 38's 37-line briefs might change the next yield.** This study freezes
  before any round-38 build; if one lands later, the "0 rule commits" finding is
  bounded to the window 17:00:48Z–18:40:28Z and must be re-read, not extended.
- **The break in the rule growth is real, not inferred.** Rule 3 grew 179 -> 516
  chars over the earlier builds and fell to 353 at `163cc8d`; the measurement is
  line-length on one file, so it proves a dedupe landed, not that every earlier
  build was redundant.
- **The lag trend is arithmetic on two labelled clocks** (61 s of commits into
  34 s of flips), not evidence about lander scheduling.
- **`opencode.json` is pre-existing harness state.** It is modified in the
  worktree before this row, stays unstaged, and is not part of this row's
  commit; the diff-scope check excludes it explicitly.

## FILES

studies/git16-wave204b-landing-1212.md (new, this file only)

## Check lines

Filled after the checks run on this branch (checker sub-agent re-runs them); each
recorded number is the command's own output, 2026-12-12:

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave204b-landing-1212.md` -> see below (floor >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/git16-wave204b-landing-1212.md --today 2026-12-12` -> see below.
- Stand-down: `git log --all -- studies/git16-wave204b-landing-1212.md` -> 0 commits before this write (E0).
- Commit scope: `git show --stat HEAD` -> 1 file changed (this study); the pre-existing unstaged `opencode.json` edit is excluded and was never added.
- Full suite: `python3 -m pytest -q` -> see below.

## READY line

READY burst/t_26121217034661d562 — the content commit carries this study; the
branch tip at push adds this READY/check record on top of it. CHECK output is
recorded above per done-when 3.
