# git11 wave287 landing 1213: auditing my just-landed SL-F row t_2612130931302bd8fa — one first-try payload, branch sha `dc8723c` 2026-12-13T10:44:51Z re-committed patch-identical onto main as `25991c9` 2026-12-13T10:56:14Z (HEAD~1 at the repo freeze `f35ca7a`), hub done 2026-12-13T10:58:48Z — READY->LANDED only bracketed [154 s, 837 s] (hub note seconds NIC, no get_task in this clone), commit->done 154 s inside the sweep's 152-166 s band, filed->done 5238 s with 97.06% pre-commit

Study date: 2026-12-13
Seat: git11 · This row (fill19h): `t_26121311000123f0f0` (SL-GOAL study, cycle287 replacement; row-id decode filed 2026-12-13T11:00:01Z) · Subject row: `t_2612130931302bd8fa` (SL-F F-c13 one source for shown facts, burst agent git11; hub done 2026-12-13T10:58:48Z per this row's brief; row-id decode filed 2026-12-13T09:31:30Z) · Landed sha: `25991c9581f7881414a54ba77a6dbb4cc52154f7` (git-measured, == HEAD~1 at the repo freeze `f35ca7a`, on origin/main; `skills/superleader/references/memory-playbook.md` blob `261efbf182b4453cf0a11365fc1aa051ead5888b` == HEAD blob)
Slug: `git11-wave287-landing-1213` · File: `studies/git11-wave287-landing-1213.md`

FILES: studies/git11-wave287-landing-1213.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git11-wave287-landing-1213.md` -> absent before this write (exit 1); `git log --all --oneline -- studies/git11-wave287-landing-1213.md | wc -l` -> 0; `git log --all --oneline --grep=wave287 | wc -l` -> 0 (no wave287 study from any row on any ref). The fill19h brief allocates this slug to seat git11 alone. No row landed this slug first, so nothing is stood down and this file is written.

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

- **ASKS:** Audit the note chain of my just-landed row `t_2612130931302bd8fa` end to end — claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> STUDY note / SEEN pytest line -> READY at/by/sha -> LANDED note sha/at — with its READY->LANDED latency, first-try vs FIX rounds, then >=5 dated sources and a ranked fleet lesson (first = do first), in `studies/git11-wave287-landing-1213.md` only, never inventing a number. Stand down first if another row landed this slug.
- **BEST:** The landed sibling pattern of this study family (`studies/git46-wave281-landing-1213.md`, `studies/git4-wave240-landing-1212.md`, `studies/git30-wave269-landing-1213.md`): a per-leg tiered evidence table with freeze times, brackets where a hub clock is missing, a 6-column dated-sources table and lessons scored on G/M/D/C/N. And this repository's own measurement: a git object's time is immutable and re-readable, so every leg that touched git is tier M.
- **DATA:** Measured 2026-12-13 this run: the row branch `origin/burst/t_2612130931302bd8fa` (local ref equal) tips at `dc8723c` "t_2612130931302bd8fa: the agent left these changes uncommitted" 2026-12-13T10:44:51Z, 1 file +8/-8; the payload on `origin/main` is `25991c9` "SL-F F-c13-one-source-for-shown-facts (burst agent git11, row t_2612130931302bd8fa)" 2026-12-13T10:56:14Z, an identical patch (+8/-8, same file, `diff` of the two patches empty), == HEAD~1, with the file's blob equal to HEAD's; neither commit is an ancestor of the other. `git log --all --oneline --grep=t_2612130931302bd8fa` returns exactly those 2 commits — no FIX round, no rebrief. The Feed `54a9644` (09:31:32Z) deleted the planned brief `docs/next_rows/F-c13-one-source-for-shown-facts.md` planned at `10e4726` (09:25:49Z). The pin test `tests/audit/test_memory_playbook_c13.py` passes live (5 tests). This row's brief relays the hub done second 10:58:48Z and the four sibling done seconds. No hub tool exists in this clone (get_task absent), so hub note seconds are NIC — named, never filled.
- **PLAN:** Write this note first, then the file in the house format: stand-down proof, freeze times, tiered evidence table per chain leg, derived intervals, findings, scored fleet lessons, dated sources, ranked conclusion, measured CHECK output (grep count, freshness tool, pin test, full suite via the checker sub-agent), READY with branch + freeze-HEAD sha; commit staging only this file.
- **DONE-10/10:** stand-down measured; every leg graded M/P/B/D/NIC with its freeze time; READY->LANDED filed as the bracket [154 s, 837 s] with both bounds derived, never a point value; >=5 dated sources with in-threshold ages; ranked conclusion with the winner first; CHECK outputs measured, not claimed; the commit stages `studies/git11-wave287-landing-1213.md` alone.

## Question

Audit the note chain of row `t_2612130931302bd8fa` (SL-F F-c13, the row that reworded `memory-playbook.md` rule 14 into the single-source command) on labelled clocks: claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> STUDY note and SEEN pytest line -> READY at/by/sha -> LANDED sha/at; READY->LANDED latency; first-try vs FIX-rounds; the sweep that zeroed the seats (10:58:41-10:58:51Z) and where this row sat in it; then >=5 dated sources and a ranked fleet lesson (first = do first). Done-when 0 first — measured above: nothing stood down.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T09:31:30Z (D, row-id decode `t_2612130931302bd8fa`; the Feed commit 2 s later confirms the filing burst).
- Plan freeze: `10e4726aab3e1788b551e7b5a9cf1396e7a3744d` 2026-12-13T09:25:49Z (M; "SL-PLAN round 44 (areas E F)").
- Feed freeze: `54a964446865cf0a7ba4823a8cdfa460013de2ac` 2026-12-13T09:31:32Z (M; "Feed: 7 planned briefs filed as board rows, and deleted the planned-brief docs).
- Content freeze on the row branch: `dc8723c31475bbcd4b64041ebfb9b5b50c055fd4` 2026-12-13T10:44:51Z (M; tree `7f94009a246b6743141d932a96479ebd3f2f2b8f`).
- Landed sha on main: `25991c9581f7881414a54ba77a6dbb4cc52154f7` 2026-12-13T10:56:14Z (M; tree `dcd29ac8c8dffc593068805c06f0ef8529e60743`, the same-rule blob as HEAD's).
- Hub done: 2026-12-13T10:58:48Z (B, this row's fill19h brief allocation line).
- Sweep pass: commits 2026-12-13T10:55:55Z-10:56:19Z (M, 5 commits on `origin/main`), done flips 10:58:41-10:58:51Z (B).
- Repo freeze: HEAD == `origin/main` == `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc`, committer 2026-12-13T10:56:19Z (M; the local `main` ref is stale at `c1d3673a` — named, not used).
- Wall-clock freeze: 2026-12-13T11:16:46Z (`date -u`, this session, before the first edit to this file).

## Evidence boundary

Tiers: **M** = measured in git/code this run; **P** = quoted inside a landed artifact; **B** = brief-relayed hub clock; **D** = row-id decode; **NIC** = not in this clone, named and never filled. This clone holds no hub tool (`get_task` absent), so the claim note, BRIEF-MIRROR/AGENT-PULSE legs, the READY note's at/by and the SEEN/FIX/LANDED note texts are NIC by construction. Nothing in this study borrows another row's missing clocks; every derived number below keys only on M/P/B/D legs and is labelled.

## Evidence table — subject row t_2612130931302bd8fa note chain, graded per leg

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filed / claim | filed 2026-12-13T09:31:30Z (decode); Feed `54a9644` 09:31:32Z deleted the planned brief `docs/next_rows/F-c13-one-source-for-shown-facts.md` (blob `6531c2013c8b`) | D + M | the row existed and its brief file was consumed by the filing Feed 2 s after the decode | the hub claim instant, the claimer, the hub `start` note (NIC) |
| E2 | Claim / BURST-404 | no 404 or mirror leg for this row in any in-clone evidence; its brief was readable in-tree (planned `10e4726`, fed `54a9644`) | M (absence) + B | this row opened on a clean claim path, not the 404/mirror path of the fill10-origin rows audited in wave240 | hub-side claim/mirror status at 09:31Z (n/p) |
| E3 | Plan / brief | `10e4726aab3e1` 09:25:49Z "SL-PLAN round 44 (areas E F)", +15 lines `docs/next_rows/F-c13-one-source-for-shown-facts.md` | M | the brief's INTENT / DONE WHEN / FILES / CHECK as filed (quoted in F5) | nothing about hub row state |
| E4 | STUDY note (FIRST-GO) | five-part note (ASKS/BEST/DATA/PLAN/DONE-10/10) at the top of `memory-playbook.md`, renewed to row `t_2612130931302bd8fa`, inside the landed payload (blob `261efbf182b4`) | M (+P) | the FIRST-GO door ran before the content edit and the note rode inside the commit, so the leg is archive-grade without hub reads | that `tools/test_study_door.py` ran: the tool is absent in this tree, named not claimed |
| E5 | SEEN pytest line | STUDY note DATA line: "the pin test `tests/audit/test_memory_playbook_c13.py` passes today (5 tests, run before this edit)" | P | the builder's own SEEN leg: the pin test ran before the edit, 5 tests | the lander's SEEN note text/instant (NIC) |
| E6 | Pin test live | 2026-12-13T11:16:46Z freeze window, `tests/audit/test_memory_playbook_c13.py`, **5 passed** (this session) | M | the landed rule 14 still satisfies its pin today | the hub-side SEEN line |
| E7 | Work / content freeze | `dc8723c3147` 10:44:51Z "the agent left these changes uncommitted", 1 file +8/-8, tree `7f94009a246b` | M | the row's content was frozen by the turn-end auto-commit at 10:44:51Z; the branch (local and origin) tips there | that this commit *is* the READY sha — inference (only surviving tip), READY note NIC |
| E8 | READY | sha candidate `dc8723c3147`; instant/by NIC | M (sha exists) + NIC | the only sha a READY could have named survived on the row branch | READY instant, author, note text (NIC) |
| E9 | Landed | `25991c9581f7` 10:56:14Z, 1 file +8/-8, patch byte-identical to E7's (`diff` of the two patches is empty), on `origin/main`, == HEAD~1 at the repo freeze, file blob == HEAD blob | M | a first-try replay of the same patch onto the main tip: no conflict, no adaptation, no rebuild | the hub LANDED note's at/by (NIC) |
| E10 | Hub done | 2026-12-13T10:58:48Z | B | the row closed 154 s after its landing commit | the hub note itself |
| E11 | First-try / FIX | `git log --all --oneline --grep=t_2612130931302bd8fa` -> exactly 2 commits (`dc8723c`, `25991c9`), neither a FIX; no rebrief row with this id | M (absence) | no FIX round and no re-READY: the row landed first-try | any hub-side note this clone cannot see |
| E12 | Sweep neighbours | commits `95dbaa97b7` 10:55:55Z, `2793871689` 10:56:03Z, `10f5475d151` 10:56:11Z, `f35ca7a2c52` 10:56:19Z; done 10:58:41Z / 10:58:43Z / 10:58:46Z / 10:58:51Z | M + B | the pass was 5 commits in 24 s and 5 done flips in 10 s, commit order == done order; this row 4th on both | the other rows' internal chains |

## Derived intervals (stdlib arithmetic on E1-E12; labelled, not new sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed (D) -> content freeze (M) | 09:31:30Z -> 10:44:51Z | 4401 (1h13m21s) |
| content freeze (M) -> landed commit (M) | 10:44:51Z -> 10:56:14Z | 683 (11m23s) |
| landed commit (M) -> done (B) | 10:56:14Z -> 10:58:48Z | 154 (2m34s) |
| filed (D) -> landed commit (M) | 09:31:30Z -> 10:56:14Z | 5084 (1h24m44s; 97.06% of filed->done) |
| filed (D) -> done (B) | 09:31:30Z -> 10:58:48Z | 5238 (1h27m18s) |
| READY (NIC) -> done (B) | 10:44:51Z lower bound on READY, 10:56:14Z upper bound | [154, 837] bracket |

Sweep lag band (commit -> done, M commits + B done seconds): git10 166 s, git41 160 s, git49 155 s, git11 154 s, git46 152 s — mean 157.4 s, span 14 s.

## Findings

1. **claim/opening path — clean, not 404.** The row was planned (`10e4726`, 09:25:49Z), its brief doc deleted by the filing Feed (`54a9644`, 09:31:32Z) 2 s after its row-id decodes, and its content froze at `dc8723c` (10:44:51Z). No BURST-404 or BRIEF-MIRROR leg exists for this row in any in-clone evidence (E2): the seat-zeroing that created this fill19h wave was the READY->LANDED sweep itself, not a mirror recovery — unlike the fill10-origin row audited in `studies/git4-wave240-landing-1212.md`.
2. **SEEN leg — the builder's pytest line is inside the payload.** The STUDY note's DATA line carries the pin test's 5-test run before the edit (E5, P), and the pin passes live today (E6, M). The lander's SEEN note text is NIC (E5); the leg is provable without it.
3. **First-try, and the two shas are different objects.** The row branch's surviving tip `dc8723c3147` (10:44:51Z) and the landed payload `25991c9581f7` (10:56:14Z) carry a byte-identical patch for the same file, and neither is an ancestor of the other (`git merge-base --is-ancestor` NO both ways). The sweep re-commits the payload patch onto the main tip. A sha-identity check would have called this clean landing a conflict; it is not one (E9, M).
4. **READY->LANDED is only a bracket here.** READY's instant is NIC; it is bounded below by the content freeze (the branch's only candidate sha, 10:44:51Z) and above by the landing commit (the lander lands READY rows, 10:56:14Z). READY->LANDED therefore lands in **[154 s, 837 s]** — the lower bound is the same 154 s as the commit->done lag, not a measured READY latency (E7-E10).
5. **97.06% of row life predates the landing commit.** filed 09:31:30Z -> landed 10:56:14Z is 5084 s of the 5238 s filed->done; the LANDED->done leg is 154 s (2.94%). The prior-wave pattern repeats: 93.3% (wave269, `studies/git30-wave269-landing-1213.md` F5) and 96.6% (wave279b, `studies/git25-wave279b-landing-1213.md` F5) — three waves now agree that latency work lives upstream of the sweep.
6. **The commit->done lag is the sweep pass's clock, not the row's.** Across the 5 rows of this pass the lag is 152-166 s (mean 157.4 s, span 14 s), commit order == done order (E12). A single-row lag figure quotes the pass; per-row variation in this pass is inside 5% of the mean.
7. **The subject row's own DONE WHEN is checkable in-clone, item by item.** Against the planned brief quoted at `10e4726` (E3): rule 14 reworded in place with no renumber and no second rule (M, the diff touches one rule; the pin test asserts rules 1-14 in order); the marker stands alone directly above rule 14 (M, pin test); exactly one matching checklist line (M, pin test); the rule commands without exam wording or private identity (M, pin test asserts no `C13`/`exam-case`/`@`/url/home-path in the rule); `python3 -m pytest -q` green (M, this row's suite run in §CHECK output).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6), not more evidence; **M** = measurable for the next similar wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged repeat (S02 reform). Ties break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Quote both shas in every allocation line — the row-branch (READY-candidate) sha and the LANDED sha — and prove first-try by patch equality, never by sha identity.** This row's `dc8723c3147` -> `25991c9581f7` carried an identical patch with no ancestry either way (E9, M); a sha-identity check misreads a clean first-try as a conflict, and a single-sha note loses either the branch provenance or the main trace. Zero code: one relay habit plus `diff <(git show a^..a) <(git show b^..b)`. | 4 | 5 | 5 | 5 | 5 | **24** |
| 2 | **Keep the FIRST-GO STUDY note inside the payload commit.** This row's five-part note is readable from the landed blob alone (E4), so the chain's first leg needs no hub read; the pin test's SEEN line rides with it (E5). A note written only onto the row is lost to this clone. | 4 | 5 | 5 | 5 | 4 | **23** |
| 3 | **Name hub-note legs NIC and bracket the latency, never fill them by decode or sibling analogy.** READY->LANDED is [154 s, 837 s] here (E7-E10); the claim instant and the lander's SEEN/LANDED note seconds are absent from every burst clone, and the 154 s that looks like a point value is the sweep's band, not a READY clock. | 4 | 4 | 5 | 5 | 5 | **23** |
| 4 | **Band the commit->done lag per sweep pass, never quote it as a row property.** 152-166 s across 5 rows (mean 157.4 s, span 14 s, E12): the per-row spread is pass noise. Fleet reports carry the band with rows as samples, so a 14 s difference never becomes a "slow row" claim. | 4 | 5 | 4 | 5 | 4 | **22** |
| 5 | **Report row life as pre-commit vs landing shares.** 97.06% pre-commit here (F5) after 93.3% and 96.6% in waves 269/279b: latency work belongs upstream of the sweep, and the lander pass is under 3% of the clock in all three. | 3 | 5 | 5 | 5 | 3 | **21** |

**Winner: lesson 1 first** — it is the only one that converts an otherwise-unreadable leg (two different objects carrying one payload) into a decidable check, at the cost of a quoting habit the briefs already half-practice.

## Prior work read (fleet first, cited not duplicated)

- `studies/git46-wave281-landing-1213.md` (study date 2026-12-13): the house study format mirrored here, its freeze-HEAD READY pattern, and its "relay the legs" lesson (its E12 finding that the brief carried none of the READY/claim/mirror/LANDED-sha legs).
- `studies/git4-wave240-landing-1212.md` (2026-12-12): the bounded-below READY->LANDED treatment (>=172 s, no relayed READY second) and the BURST-404-origin distinction this row's chain does not carry (F1).
- `studies/git30-wave269-landing-1213.md` (2026-12-13) and `studies/git25-wave279b-landing-1213.md` (2026-12-13): the pre-commit shares 93.3% / 96.6% (F5) that this row extends to 97.06%.
- `tests/audit/test_memory_playbook_c13.py` (in tree): the 5-test pin of rule 14 that supplies the SEEN leg's evidence, run live this session.

## Risks and open questions

- Every hub-side leg (claim note, READY at/by, SEEN, FIX, LANDED note text) is NIC in this clone; a hub read (`get_task`, notes=15) would turn the [154 s, 837 s] bracket into a point value and name the READY author. Nothing here is filled by analogy.
- The READY sha `dc8723c3147` is an inference — the row branch's only surviving tip, on both the local ref and origin. The bracket's bounds (content freeze, landing commit) hold regardless of which sha the READY named.
- The four sibling done seconds are brief-relayed (B); their commit seconds are M. Their internal chains are unaudited here (E12).
- `tools/test_study_door.py` (the FIRST-GO check named in kit rule FIRST-GO) is absent in this tree: noted, no claim made about it.
- Local `main` is stale at `c1d3673a` while `origin/main` sits at the sweep tip `f35ca7a2c52`: all main-line facts above were read from `origin/main`.

## Other open rows (cited at this freeze, evidence only, none touched)

Per this row's fill19h brief: 20 BURST-404 mirror-pending (fill19g, all 404-mirror), 5 todo backlog, 0 blocked git, 5 landings since 10:50 (cycle286 BASE); the goal state this wave restores is open >=50 and every-seat >=1.

## Sources

Reference date: 2026-12-13. Thresholds: tool/code/data 60 days, method 2 years (`tools/study_freshness_check.py`, 2026-12-10). In-threshold dated sources: 9, all inside their class at this freeze.

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's fill19h brief (allocation lines) | 2026-12-13 | hub brief text on this row; sweep window 10:58:41-10:58:51Z, done seconds, goal state | brief/hub (60d) | subject row id, hub done 10:58:48Z, sibling done seconds, other-open-row state |
| 2 | git commit `10e4726aab3e1788b551e7b5a9cf1396e7a3744d` | 2026-12-13 (09:25:49Z stamp) | "SL-PLAN round 44 (areas E F)"; blob `6531c2013c8b3e897e1f79d61d21bde3a9b73214` | git/tool (60d) | the subject brief verbatim (E3, F7) |
| 3 | git commit `54a964446865cf0a7ba4823a8cdfa460013de2ac` | 2026-12-13 (09:31:32Z stamp) | "Feed: 7 planned briefs filed as board rows, 0 dropped" | git/tool (60d) | the filing instant of the subject row (E1) |
| 4 | git commit `dc8723c31475bbcd4b64041ebfb9b5b50c055fd4` | 2026-12-13 (10:44:51Z stamp) | "t_2612130931302bd8fa: the agent left these changes uncommitted" | git/tool (60d) | content freeze, READY-sha candidate (E7-E8) |
| 5 | git commit `25991c9581f7881414a54ba77a6dbb4cc52154f7` | 2026-12-13 (10:56:14Z stamp) | "SL-F F-c13-one-source-for-shown-facts (burst agent git11, row t_2612130931302bd8fa)" | git/tool (60d) | the landed payload and its identical patch (E9) |
| 6 | `skills/superleader/references/memory-playbook.md` at HEAD | 2026-12-13 | blob `261efbf182b4453cf0a11365fc1aa051ead5888b` (== the landed blob) | code/tool (60d) | rule 14's landed text, marker, checklist line, STUDY note (E4-E6, F7) |
| 7 | `tests/audit/test_memory_playbook_c13.py`, live run | 2026-12-13 | 5 passed, this session | code/tool (60d) | the SEEN pytest leg re-run (E6) |
| 8 | Sweep commits `95dbaa97b7` / `2793871689` / `10f5475d151` / `f35ca7a2c52` | 2026-12-13 (10:55:55Z-10:56:19Z stamps) | 5 commits in the 24 s pass on origin/main | git/tool (60d) | the sweep band and order (E12, F6) |
| 9 | Prior fleet studies `git46-wave281-landing-1213.md` (2026-12-13), `git4-wave240-landing-1212.md` (2026-12-12), `git30-wave269-landing-1213.md` / `git25-wave279b-landing-1213.md` (2026-12-13) | 2026-12-12 / 2026-12-13 | in-tree `studies/` | method (2y) | the pre-commit shares and bracket treatment extended here (F5) |

Proven vocabulary (undated in file, cited for shape only, not counted as dated sources): `docs/howto/landing-events.md` and `superleader/ready_note.py` — the READY/SEEN/FIX/LANDED note spellings the chain legs are named after.

## Ranked conclusion (first = do first)

**C1** latency truth, **C2** replayability, **C3** cost (5 = a quoting habit the fleet already has), **C4** no invented data (brackets/NIC where clocks miss).

| Rank | Rule | C1 | C2 | C3 | C4 | Total |
|---|---|---|---|---|---|---:|
| 1 | Relay BOTH shas with both freeze seconds in every allocation line — row-branch sha `dc8723c3147` @ 10:44:51Z and LANDED sha `25991c9581f7` @ 10:56:14Z here — and let the READY->LANDED bracket follow from them. | 5 | 5 | 5 | 5 | **20** |
| 2 | Prove first-try by patch equality between the row branch and the main commit (`diff` of the two patches empty here); sha inequality alone is never a conflict signal, since the sweep re-commits the payload onto the main tip. | 5 | 4 | 5 | 5 | **19** |
| 3 | Band commit->done per sweep pass (152-166 s, mean 157.4 s this pass); carry per-row values as samples of the band, never as row properties. | 4 | 4 | 5 | 5 | **18** |
| 4 | File hub-note legs NIC and READY->LANDED as a bracket ([154 s, 837 s] here) until a hub read exists; a decode never substitutes for the READY second. | 4 | 5 | 4 | 5 | **18** |
| — | R0. Quote one lag figure per row as its own property (rejected: the pass's 14 s span is band noise; a per-row figure misattributes the sweep's clock to the row). | 1 | 2 | 5 | 2 | **10** |

Ranking note: rules 1-2 are the same habit at two depths (quote both shas, then read them as a patch pair) and together retire the only leg this audit could not close; rule 4 keeps the honesty constraint that made rule 1's numbers usable at all.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave287-landing-1213.md` -> **34** (>= 5, Done-when 1; measured on the final committed file).
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave287-landing-1213.md` -> exit 0, `dated=17`, no STALE line (measured on the final committed file).
- Scope: `git status --porcelain` -> one `?? studies/git11-wave287-landing-1213.md` plus the pre-existing ` M opencode.json` (harness environment config, present before this row's first edit, never staged).
- Pin test (SEEN leg, live): `python3 -m pytest -q tests/audit/test_memory_playbook_c13.py` -> 5 passed.
- Subject-row landing replay: `git log --all --oneline --grep=t_2612130931302bd8fa` -> 2 lines; `git merge-base --is-ancestor dc8723c 25991c9` -> exit 1 and the reverse also exit 1; `git log origin/main --oneline --since=2026-12-13T10:55:00Z --until=2026-12-13T10:57:00Z | wc -l` -> 5.
- Suite: `python3 -m pytest -q` -> **5093 passed, 4 skipped, 312 xfailed in 72.68s (0:01:12)** (exit 0, run by the checker sub-agent this session).

## CHECK output (measured, not claimed)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave287-landing-1213.md
34
# >= 5 dated sources carried (Done-when 1)

$ python3 tools/study_freshness_check.py studies/git11-wave287-landing-1213.md
studies/git11-wave287-landing-1213.md: dated=17 oldest=2026-12-10 reference=2026-12-13
$ echo exit=$?
exit=0
# no STALE line printed and exit 0 (a stale tool-class source would print STALE and exit 1);
# oldest dated source 2026-12-10 sits inside the 2y method class of the prior studies

$ python3 -m pytest -q tests/audit/test_memory_playbook_c13.py
5 passed in 0.06s
# the SEEN leg re-run live this session

$ git log --all --oneline --grep=t_2612130931302bd8fa
dc8723c t_2612130931302bd8fa: the agent left these changes uncommitted
25991c9 SL-F F-c13-one-source-for-shown-facts (burst agent git11, row t_2612130931302bd8fa)
# exactly 2 commits name the row: no FIX round, no rebrief (E11)

$ git merge-base --is-ancestor dc8723c 25991c9 ; echo exit=$? ; git merge-base --is-ancestor 25991c9 dc8723c ; echo exit=$?
exit=1
exit=1
# neither sha is an ancestor of the other: a first-try replay, not a conflict (E9)

$ git log origin/main --oneline --since=2026-12-13T10:55:00Z --until=2026-12-13T10:57:00Z | wc -l
5
# the sweep pass: 5 commits in 24 s (E12)

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 72.68s (0:01:12)
# the suite the subject row's DONE WHEN line 5 names, run on this row's tree
```

## READY

READY: branch `burst/t_26121311000123f0f0` @ `f35ca7a2c52a83e603669a27aba4c7ebe0ac80fc` (HEAD == origin/main at this row's freeze, before this commit); this READY line lands in the commit that carries this file, so the line and the sha it names are never the same object. Subject landed sha `25991c9581f7881414a54ba77a6dbb4cc52154f7` (git-measured, HEAD~1, on origin/main). CHECK output above, measured this session: brief CHECK **34** >= 5; freshness exit 0, `dated=17`, no STALE; pin test 5 passed; full suite **5093 passed, 4 skipped, 312 xfailed in 72.68s (0:01:12)**. The pre-existing `opencode.json` modification (present before this row's first edit) is harness-written environment config outside this row's brief; it is not staged — the commit stages the `studies/` path explicitly.

## FILES

studies/git11-wave287-landing-1213.md (new; this file only)