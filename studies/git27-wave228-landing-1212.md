# Wave-228 landing 21:43:03Z-21:43:23Z: seat git27's cycle212 study row `t_261212184916172d24` flipped done 21:43:05Z (position 2 of 10) with a relayed SEEN+READY second of 21:27:11Z — so READY->LANDED is 954 s as a fused-relay point (786 s relay->squash + 168 s squash->LANDED), never the 168 s squash leg alone, and 88.81 % of its 10429 s filed->LANDED life sits before its own payload freeze (21:23:38Z) in a leg no in-clone carrier splits, because this payload quoted no pickup/reset stamp

Slug: `studies/git27-wave228-landing-1212.md` · Study date: 2026-12-13 · Seat: git27
This row: `t_26121221463990c254` (SL-GOAL fill10, cycle228 replacement for seat
git27; decodes to filed 2026-12-12T21:46:39Z, 157 s after the 21:44:02Z leader
probe and 196 s after the wave's last flip at 21:43:23Z). Subject row:
`t_261212184916172d24` (seat git27, SL-GOAL study `git27-wave212-landing-1212`
[fill7] / cycle212 replacement), hub done 2026-12-12T21:43:05Z (this row's
brief), landed squash `afad9e01a294f7fa249e5281fad6a3ce1d13aa56` (git committer
2026-12-12T21:40:17Z, converted from `-05:00`), carrying the payload
`studies/git27-wave212-landing-1212.md` (1 file, +563 lines, blob
`4f77c5f78068e69b6a3c0a5776226727047334d8`).

FILES: `studies/git27-wave228-landing-1212.md` (new; the only file this row adds).

Freeze times, each named on the line that uses it, never smoothed: the wave-228
hub window is the ten done seconds 2026-12-12T21:43:03Z-21:43:23Z (first flip
git42, last flip git45; tier B, this row's brief); the leader probe at
2026-12-12T21:44:02Z reports OPEN=0 for each of the ten seats (tier B, brief,
context only, never an input to an interval). Git clocks this run (tier M,
`git show --date=iso-strict`, converted from the `-05:00` committer offset):
the wave-228 squash run `c8da6f9` (21:40:11Z) to `c059b23` (21:40:53Z), 10
contiguous first-parent commits replayed this run, subject squash `afad9e0`
at 2026-12-12T21:40:17Z, 2nd of the 10. Repo freeze in this worktree: HEAD
`515968e353b54325358e1757e39c21c7df61283f` on branch
`burst/t_26121221463990c254`. Wall-clock freeze of this study
2026-12-13T01:18:45Z UTC (`date -u`, measured this session; the wave's own
date is 2026-12-12). The board is not in this clone (`.gitignore:8` excludes
`.superleader/`), so no board clock is recomputed here and no hub-side second
is invented.

The label "wave-228" is brief-supplied (cycle228 replacements); the ten commit
subjects carry fill tags, not the word "wave" (tier M), so it names this row's
brief cycle, never a commit field.

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (present before this row's first edit). The push path itself
excludes it (`burst/supervisor.py:520` adds `:!opencode.json`), so it is
harness state, not row work; it stays unstaged and is never committed by this
row — commits add this study file by explicit path, never `git add -A`
(precedent `studies/git35-wave228-landing-1212.md:37-42`, 2026-12-12).

## Stand-down (Done-when 0), measured before writing

- `ls studies/git27-wave228-landing-1212.md` -> absent this run (brief CHECK
  red: grep exit 2, "No such file or directory", measured 2026-12-13).
- `git log --all --oneline --grep=t_26121221463990c254` names only rows of
  other seats at HEAD; no commit adds this slug, and the 8 same-wave sibling
  audits present are other seats' (git4/git9/git10/git11/git20/git35/git42/
  git45; git22's slug is likewise absent) — no stand-down, this file proceeds.

## STUDY note (FIRST-GO, 5 parts, written before the first edit to this file)

- **ASKS:** Audit seat git27's wave-228 land — subject row
  `t_261212184916172d24` (the fill7 wave212 study row; brief relays done
  21:43:05Z and a fused SEEN+READY second 21:27:11Z, with no BURST-404 tag on
  this allocation line) — its note chain (claim/BURST-404 -> BRIEF-MIRROR ->
  SEEN pytest line -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency as far as evidence bounds it, first-try vs FIX rounds, its position
  in the ten-seat fill10 cohort and the 10-commit squash run, then >=5 dated
  sources and a ranked fleet lesson (first = do first). One studies file only.
- **BEST:** Extend this seat's own audit chain and the same-wave siblings
  instead of rebuilding the method. The subject payload
  `studies/git27-wave212-landing-1212.md` (2026-12-12) is this row's own
  predecessor: it recorded its content commit `764940b` (543 insertions) and
  its wall freeze 21:23:38Z, which splits the pre-READY span at the freeze
  even though no pickup stamp was quoted. The same-wave
  `studies/git35-wave228-landing-1212.md` (2026-12-12) fixed the fused-relay
  bound and the ten-seat ladder; this file re-prices only the git27 row and
  adds what the git35 split makes visible by contrast: git27's pre-freeze leg
  (9262 s, 88.81 %) cannot be split into pickup vs authoring in-clone, so the
  quote-the-pickup habit is the lesson, not a cohort latency claim.
- **DATA:** measured 2026-12-12/13 in this clone at HEAD `515968e`. Subject
  `afad9e0`: parent `c8da6f9` (git42), child `0ab3f99` (git11), committer
  21:40:17Z, author == committer (lander squash), 1 file +563
  (`studies/git27-wave212-landing-1212.md`, blob `4f77c5f7` == blob at HEAD);
  exactly one commit across `--all --grep=t_261212184916172d24` names the
  subject row, path log a single create, ancestor of HEAD. Board notes are
  not in the clone (`.gitignore:8`) and `notes_of` drops `at`
  (`burst/supervisor.py:102-106`, re-read this run), so claim/BURST-404/
  BRIEF-MIRROR seconds and the READY note's own sha are NIC; the brief relay
  (B) supplies done 21:43:05Z and fused SEEN+READY 21:27:11Z; the payload
  itself (P) supplies the 21:23:38Z wall freeze and content commit `764940b`.
- **PLAN:** (1) stand-down check and brief CHECK red first (done, above);
  (2) evidence table with a tier per cell; (3) replay subject squash, parent/
  child, blob identity, 10-commit run; (4) chain arithmetic on disjoint
  clocks: READY->LANDED as a fused-relay point with bound named, squash leg
  kept separate, pre-freeze leg split at the payload freeze; (5) ten-seat wave
  position re-verified against the replay; (6) first-try verdict on named
  carriers; (7) ranked conclusion, winner first; (8) brief CHECK, freshness
  tool and full suite, re-run by the checker sub-agent.
- **DONE-10/10:** evidence table carrying the subject row id, a tier per
  timestamp and its LANDED sha; READY->LANDED as a point with its bound named
  and no squash clock quoted as the wait; pre-freeze leg priced separately
  from freeze->relay; ten-seat ladder with arrival-order reading; first-try
  verdict on carriers; >=5 dated sources inside thresholds; ranked conclusion
  winner first; `git status` shows only this studies file added by this row
  (pre-existing `opencode.json` harness edit excluded); full
  `python3 -m pytest -q` green with its pass count on the RESULT line.

## Question

Seat git27's fill7 wave212 study row `t_261212184916172d24` flipped done at
2026-12-12T21:43:05Z (squash `afad9e0`, committer 21:40:17Z), 2nd of the ten
allocated wave-228 flips, zeroing the seat (OPEN=0 at the 21:44:02Z probe,
tier B) and creating this study's row. Which chain legs are repo-provable for
that row, how long was READY->LANDED (and how does it relate to the 168 s
squash->LANDED offset), was it first-try, where did it sit in the ten-seat
cohort and the 10-commit squash run, and where does this row's latency live?

The stamps force: the commit names the row and is an ancestor of HEAD, so
pairing is git-provable (F1); the payload quotes its own wall freeze at
21:23:38Z, so filed->freeze is 9262 s on a payload clock while the claim
note's own second and any pickup stay NIC (F2); the brief relays a fused
SEEN+READY second (21:27:11Z) and a done second (21:43:05Z), so READY->LANDED
is a relayed point of 954 s with a code-ordered bound, never a squash-clock
number (F3); the mainline commit is the lander's squash (author == committer
== 21:40:17Z, single create) post-dating the READY relay by 786 s, so
squash->LANDED (168 s) is a separate, smaller leg (F4); the row is
first-try-in-evidence on named carriers (F5). The ranked lesson follows F2/F3.

## Prior work read first (cite, do not duplicate)

1. The subject payload — `studies/git27-wave212-landing-1212.md` (2026-12-12):
   this subject row's own deliverable. Its CHECK/READY record quotes the
   content commit `764940b` (1 file, 543 insertions), its wall freeze
   2026-12-12T21:23:38Z and its READY line naming branch
   `burst/t_261212184916172d24` (`:496-535`). Reused, not re-derived.
2. Same-seat predecessor chain — `studies/git27-wave204-landing-1212.md` and
   `studies/git27-wave175-landing-1212.md` (both 2026-12-12, via the payload):
   the tier-per-cell table and commit->LANDED point vs READY->LANDED bracket
   discipline this file inherits.
3. Same-wave sibling ladder — `studies/git35-wave228-landing-1212.md`
   (2026-12-12): the fused-relay bound (0, point], the arrival-order ladder
   998/954/763/763/637/562/495/412 s, the two-cadences reading and git27's
   row in its wave table (`:237`), re-verified against this run's replay.
4. Same-wave cross-checks — `studies/git11-wave228-landing-1212.md` and
   `studies/git42-wave228-landing-1212.md` (both 2026-12-12): their git27
   rows (squash `afad9e0`, done 21:43:05Z, lag 168 s, filed->LANDED 10429 s)
   cross-check E4/E7 here.
5. Note grammar and landing gate (code, re-read this run 2026-12-12/13) —
   `burst/supervisor.py:102-106` (`notes_of` drops `at`); `:474` (HTTP
   401/403/404 on the brief fetch posts the BURST note, returns `nobrief`);
   `:537-538` (green pytest, then `SEEN:` pytest line, then
   `READY <branch> <sha12>` back-to-back); `:520` (`opencode.json` excluded).
6. Row-id decode convention — `tests/test_fill23_claim_to_land_1210.py:147`
   (2026-12-11): filing = first 12 digits as YYMMDDHHMMSS UTC.
7. Freshness rule — `tools/study_freshness_check.py:4-8` (2026-12-12): a dated
   source is a `YYYY-MM-DD` on a non-heading line under a Sources heading;
   tool stale after 60 d, method after 2 y.

## Evidence table (clock and tier named on every time)

Tiers: **M** = measured in git/code this run (2026-12-12/13); **B** =
brief/hub-stated 2026-12-12, not re-measurable in clone; **P** = quoted by
the landed payload itself; **D** = arithmetic on labelled clocks, computed
this run; **NIC** = not in clone.

| # | Row / artifact + at-time | Fact | Tier |
|---|---|---|---|
| E0 | This file; slug `studies/git27-wave228-landing-1212.md` | Absent before writing (measured): `ls` fails, brief CHECK exit 2, no commit adds the slug; sibling wave228 audits present are other seats — no stand-down | M |
| E1 | Subject row `t_261212184916172d24`; row-id stamp | Filed 2026-12-12T18:49:16Z (first 12 digits `261212184916` = YYMMDDHHMMSS UTC; convention `tests/test_fill23_claim_to_land_1210.py:147`). This audit row `t_26121221463990c254` decodes to 2026-12-12T21:46:39Z: 157 s after the probe, 196 s after the last flip | D |
| E2 | Subject kind | SL-GOAL study `git27-wave212-landing-1212` [fill7] (cycle212 replacement), seat git27 — read from the squash subject | M |
| E3 | Claim / BURST-404 / BRIEF-MIRROR legs for the subject | None relayed for git27: this fill10 allocation line carries no BURST-404 origin tag (unlike git9/git10/git20) and no mirror note; the claim note's own second is NIC — `.superleader/` gitignored (`.gitignore:8`) while `notes_of` drops `at` (`burst/supervisor.py:102-106`). No 404 leg is priced for this row | NIC / M (code) |
| E4 | Subject squash `afad9e01a294f7fa249e5281fad6a3ce1d13aa56`, committer 2026-12-12T16:40:17-05:00 = 21:40:17Z; parent `c8da6f9` (git42), child `0ab3f99` (git11); 1 file +563 | Git-clock landing: exactly one studies file (`git27-wave212-landing-1212.md`, blob `4f77c5f7`); subject names seat git27 + row id; author == committer (lander squash); ancestor of HEAD (exit 0, measured this run) | M |
| E5 | Landed file path log + blob identity | `git log --oneline -- studies/git27-wave212-landing-1212.md` -> exactly 1 commit (the create in E4). Blob `4f77c5f7` at `afad9e0` == blob at HEAD (measured this run) | M |
| E6 | SEEN / READY notes for the subject | Brief relays one fused second, SEEN+READY 21:27:11Z (B). Code order (M, re-read this run): after green pytest on the pushed branch, `SEEN: pytest on the branch: ...` then `READY <branch> <sha12>` are posted back-to-back (`burst/supervisor.py:537-538`). The READY note's own sha/at/by are NIC — `git rev-parse --verify refs/heads/burst/t_261212184916172d24` exits 128 this run (branch pruned), so the gate's prefix-match cannot be re-verified in-clone | B (second) / M (order, branch absent) / NIC (sha) |
| E7 | Hub LANDED (done) 2026-12-12T21:43:05Z for `t_261212184916172d24`; squash `afad9e0` | Hub LANDED clock as allocated in this fill10 brief; stays B. The LANDED note text/sha is NIC; `afad9e0` is the commit the row's work is provably in. Cross-checked by siblings (`studies/git35-wave228-landing-1212.md:237`, lag 168 s; `studies/git42-wave228-landing-1212.md:47`) | B (time) / M (sha) |
| E8 | FIX rounds for the subject row | Exactly one commit across `git log --all --grep=t_261212184916172d24` names the row (E4) and its file path log is a single create (E5); the brief relays a single fused SEEN+READY second and no FIX. So: first-try-in-evidence, a tier-M/B bounded negative; hub FIX notes NIC | B (negative) / M |
| E9 | Payload self-stated content commit + freeze | Payload quotes: content commit `764940b` (1 file, 543 insertions; object absent from this clone now, pruned with the branch) and wall freeze 2026-12-12T21:23:38Z (`studies/git27-wave212-landing-1212.md:496-514`), plus its READY line naming branch `burst/t_261212184916172d24` (`:518-535`). Landed file is 563 lines: content (543) + the READY/check follow-up the payload itself describes — consistent, not independently re-provable (tip sha never published, E6) | P |
| E10 | wave-228 hub window done 2026-12-12T21:43:03Z-21:43:23Z; probe 21:44:02Z OPEN=0 each seat; scoped landed >=971 (cycle228) | Brief-supplied frame; tier B — context only, never used in an interval except against E7's own B second | B |
| E11 | The wave-228 squash run `c8da6f9` (21:40:11Z) to `c059b23` (21:40:53Z) | 10 contiguous first-parent commits replayed this run (`git rev-list --first-parent --reverse c8da6f9^..c059b23` -> 10: git42, **git27**, git11, git10, git20, git35, git9, git4, git22, git45), all SL-GOAL study rows, 1 file each; subject `afad9e0` is 2nd, parent git42 `c8da6f9`, child git11 `0ab3f99` | M |
| E12 | Brief relay coverage across the ten seats | 8 of 10 allocation lines relay a SEEN+READY second (incl. git27 21:27:11Z); git11 relays a 404 instant + pulse-flip todo; git45 relays only a census todo (census in sibling ladder). Per-row censoring is therefore required; git11/git45 stay censored below | B |
| E13 | The BURST-404 mechanism (for rows whose chain opens there) | `burst/supervisor.py:474`: an HTTP 401/403/404 on the brief fetch posts `BURST <rid>: the brief ... is not readable ...` and returns `nobrief` — no worktree, no agent turn. No such leg relayed for git27 (E3), so none is priced here | M |

## Chain arithmetic (D, computed 2026-12-12/13) — disjoint clock legs only

| Leg (one named clock each) | From -> To | Seconds | Share of filed->LANDED |
|---|---|---|---|
| Filed (E1, D) -> payload wall freeze (E9, P) | 18:49:16Z -> 21:23:38Z | 9262 (2 h 34 m 22 s) | 88.81 % |
| Payload wall freeze (P) -> relayed SEEN/READY second (E6, B) | 21:23:38Z -> 21:27:11Z | 213 (3 m 33 s) | 2.04 % |
| Relay second (B) -> squash (E4, M) | 21:27:11Z -> 21:40:17Z | 786 (13 m 06 s) | 7.54 % |
| Squash (M) -> hub LANDED (E7, B) | 21:40:17Z -> 21:43:05Z | 168 (2 m 48 s) | 1.61 % |
| Filed -> LANDED note (total) | 18:49:16Z -> 21:43:05Z | 10429 (2 h 53 m 49 s) | 100 % |
| Filed -> relayed SEEN/READY (subtotal) | 18:49:16Z -> 21:27:11Z | 9475 | 90.85 % |

READY->LANDED latency, honestly graded: the READY second is relayed fused
with the SEEN second (E6), so the point is **954 s (15 m 54 s)** if the relay
names the READY second, and strictly smaller if it names the SEEN second —
bound **0 s < READY->LANDED <= 954 s**, labelled, never blended with the
168 s leg. The cause of the missing separate seconds is measured in code
(E3: `notes_of` drops `at`; board gitignored). Quoting 168 s as this row's
READY->LANDED would understate the relayed point 5.68x (954 / 168).

**Where this row's latency actually lives (the git27-specific split):**
filed->READY-relay is 9475 s (90.85 % of filed->LANDED), and inside it the
single dominant leg is filed->payload-freeze at 9262 s (88.81 %) — but
unlike the git35 row, whose payload quoted a branch-reset stamp splitting
filed->pickup (4585 s) from authoring, git27's payload quotes no pickup, so
this 9262 s leg is unsplittable in-clone: pickup wait, reads, authoring and
suite time all sit in it (NIC, not guessed). What is bounded is the tail:
freeze->relay is only 213 s (the payload's own CHECK record at 21:23:38Z to
the fused relay at 21:27:11Z, spanning push + gate pytest + SEEN/READY
posts per `burst/supervisor.py:537-538` order), and relay->squash is 786 s
(82.39 % of READY->LANDED) — the lander sweep had not started: the first
squash of the run lands at 21:40:11Z (E11), 786+6 s after this row's relay.
A latency target aimed at the 168 s lander tail would miss 98.39 % of this
row's life; one aimed at READY->LANDED alone would miss the 88.81 %
pre-freeze leg that precedes READY entirely.

## Wave position — the ten fill10 seats (sibling ladder, re-verified this run)

Hub done seconds and SEEN+READY relays tier B (this row's brief; ladder in
`studies/git35-wave228-landing-1212.md:234-245`, 2026-12-12); git committer
stamps tier M (replayed this run, E11); filed stamps tier D (row-id decode).
Censored cells are named, never filled by analogy.

| Pos | Seat | Row -> squash sha | Filed (D) | SEEN/READY relay (B) | Squash (M, UTC) | Hub LANDED (B, UTC) | READY->LANDED (s, D) | READY->squash (s, D) | squash->LANDED (s, D) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git42 | `t_261212195814884da2` -> `c8da6f9` | 19:58:14Z | 21:26:25Z | 21:40:11Z | 21:43:03Z | 998 | 826 | 172 |
| 2 | **git27** | **`t_261212184916172d24` -> `afad9e0`** | **18:49:16Z** | **21:27:11Z** | **21:40:17Z** | **21:43:05Z** | **954** | **786** | **168** |
| 3 | git11 | `t_261212200051482611` -> `0ab3f99` | 20:00:51Z | CENSORED (404 instant + pulse-flip todo) | 21:40:20Z | 21:43:08Z | CENSORED | CENSORED | 168 |
| 4 | git10 | `t_26121217220313aed9` -> `e467189` | 17:22:03Z | 21:30:27Z | 21:40:24Z | 21:43:10Z | 763 | 597 | 166 |
| 5 | git20 | `t_261212193306434bd9` -> `9528bd3` | 19:33:06Z | 21:30:29Z | 21:40:28Z | 21:43:12Z | 763 | 599 | 164 |
| 6 | git35 | `t_26121219302644f852` -> `9d98c8b` | 19:30:26Z | 21:32:37Z | 21:40:33Z | 21:43:14Z | 637 | 476 | 161 |
| 7 | git9 | `t_2612121722023dc510` -> `59dccb4` | 17:22:02Z | 21:33:54Z | 21:40:38Z | 21:43:16Z | 562 | 404 | 158 |
| 8 | git4 | `t_261212184911832c22` -> `68ff1cb` | 18:49:11Z | 21:35:04Z | 21:40:42Z | 21:43:19Z | 495 | 338 | 157 |
| 9 | git22 | `t_261212193010330133` -> `c55022c` | 19:30:10Z | 21:36:29Z | 21:40:46Z | 21:43:21Z | 412 | 257 | 155 |
| 10 | git45 | `t_261212193035bac286` -> `c059b23` | 19:30:35Z | CENSORED (census todo only) | 21:40:53Z | 21:43:23Z | CENSORED | CENSORED | 150 |

Computed 2026-12-12/13 (D on B hub seconds + M git stamps, ladder values
re-verified against the E11 replay this run):

- READY->LANDED ladder over the eight relayed seats: **998, 954, 763, 763,
  637, 562, 495, 412 s** — strictly non-increasing with wave position (0
  inversions), mean 698 s. git27's 954 s is the 2nd-longest, exactly where
  its READY arrival (2nd of the eight relayed, 21:27:11Z, 46 s after git42)
  predicts: the flip order is the READY arrival order for those eight.
- squash->LANDED ladder: **172, 168, 168, 166, 164, 161, 158, 157, 155,
  150 s** — non-increasing 10 of 10, mean 161.9 s; git27's 168 s ties git11
  just below the mean. Flips span 20 s, squashes span 42 s.
- git27's own gaps: flip gap from git42 = 2 s (21:43:03Z->21:43:05Z);
  squash gap from parent `c8da6f9` = 6 s (21:40:11Z->21:40:17Z). Both named,
  neither smoothed into the cadence averages.
- Filed order does not predict wave position: git27 (filed 18:49:16Z) flips
  2nd, ahead of git11 (20:00:51Z) and five seats filed at 19:30-19:58Z,
  while git9/git10 (filed 17:22Z, earliest of the cohort) flip 7th/4th with
  the longest filed->LANDED spans (15674 s / 15667 s). git27's 10429 s sits
  mid-cohort; filed->LANDED is not a cohort latency metric because the
  filed->pickup leg varies per row and is relayed for none of the ten.

## Findings

1. **READY->LANDED for git27 is 954 s as a fused-relay point, bound
   (0, 954] s, and the 168 s squash leg must never be quoted as that wait.**
   The relay precedes the squash by 786 s and the mainline commit is the
   lander's squash (author == committer == 21:40:17Z, single create, blob ==
   HEAD, E4/E5). 954 / 168 = 5.68x: quoting the squash clock understates
   this row's readiness wait nearly sixfold — the lander's 21:40Z sweep
   start, not seat effort, sets most of it (Finding 5).
2. **88.81 % of this row's life is one unsplittable pre-freeze leg.** Filed
   18:49:16Z -> payload freeze 21:23:38Z is 9262 s with no pickup quote in
   the payload (E9) and no claim second in-clone (E3). By contrast the git35
   payload quoted its reset and split filed->pickup at 4585 s (57.54 %).
   For git27 the split is simply not recoverable after landing: the branch
   is pruned (E6) and the payload carried no reset stamp to quote.
3. **The post-freeze tail is tight and fully accounted.** Freeze->relay
   213 s (push, gate pytest, SEEN then READY per `burst/supervisor.py:537-538`)
   + relay->squash 786 s (lander sweep had not started; first squash 21:40:11Z,
   E11) + squash->LANDED 168 s = 1167 s, the remaining 11.19 % of
   filed->LANDED. No unexplained post-freeze time remains to charge to the seat.
4. **First-try-in-evidence: 1 commit, 1 create, blob-equal, no FIX relayed.**
   Per E8: exactly one commit names the row in `--all --grep`, the path log
   is a single create and the blob is byte-identical at squash and HEAD.
   Landed 563 lines = payload's recorded content 543 + its own described
   READY/check follow-up (E9), so no content-loss surprise of the kind the
   seat's wave204 row showed. The verdict is a bounded negative on named
   carriers, not a per-row PASS: hub FIX notes are NIC.
5. **Position 2 of 10 is arrival order, not speed.** git27 relayed READY 2nd
   (21:27:11Z) and flipped 2nd at 21:43:05Z, 2 s behind git42; its 954 s
   READY->LANDED is the queue depth of an early arrival waiting for a
   21:40Z sweep, not slow work — its own freeze->relay tail was 213 s. Its
   168 s squash->LANDED ties the cohort's 3rd-highest on a ladder explained
   by flip cadence < squash cadence (sibling rule), not seat behaviour.
6. **The READY sha is a dead pointer; blob-equality is the surviving
   verification.** `burst/t_261212184916172d24` exits 128 this run (E6), and
   the payload's named content commit `764940b` is likewise absent (E9), so
   neither the gate's prefix-match nor the content commit can be re-verified
   in-clone. The land is instead verified by blob `4f77c5f7` at squash ==
   HEAD, ancestor exit 0, single-create path log (E4/E5/E11).
7. **Censoring stays mandatory.** git11 and git45 carry no relayed READY
   second (E12); git27's legs are computed only from its own relayed second
   and its own payload-quoted freeze, never by analogy with a sibling's
   pickup span (relayed for no seat in this wave).

## Ranked conclusion (first = do first)

Criteria (stated before scoring, 1-5, 5 best): CLOCK — keeps git/hub/payload
clocks separate and named; EVID — decidable from row-id keyed stamps and files
already in the repo; COST — misreads/rows saved on the next wave freeze;
REUSE — uses existing gates/pins/tests, builds no new module; NEW — fills a
gap no prior study already fills.

| Rank | Option | CLOCK | EVID | COST | REUSE | NEW | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | A. **Quote pickup/reset + wall-freeze stamps inside every study payload:** print filed (row-id decode), worktree branch-reset second, wall freeze and content-commit sha in the payload header, so the pre-READY span splits into filed->pickup / pickup->freeze / freeze->relay instead of one unsplittable 9262 s leg (88.81 % here) that no post-landing audit can open (winner) | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. **Price READY->LANDED as the queue leg from the relayed SEEN/READY seconds, in arrival order, never the squash clock:** per row print relayed second or CENSORED, READY->LANDED point with its (0, point] bound, READY->squash and squash->LANDED separately; 954 s here is 82.39 % sweep-start queue, 168 s is only the tail | 5 | 5 | 5 | 5 | 4 | **24** |
| 3 | C. **Keep the landed-blob==HEAD + single-create + ancestor trio as the land-integrity check** when the READY sha and content commit are dead pointers after branch prune (E6/E9 here); record the prune as expected, not as a gap to chase | 5 | 5 | 4 | 5 | 3 | **21** |
| 4 | D. **Judge first-try on named carriers only** — one commit names the row, single-create path log, blob equal at squash and HEAD, no FIX trace — stated as a bounded negative with hub FIX notes NIC | 5 | 5 | 3 | 5 | 3 | **21** |
| 5 | E. REJECTED: quote 168 s (squash->LANDED) as READY->LANDED; call the 9475 s pre-relay span "writing time"; read position 2 / 954 s as seat slowness; fill git11/git45 legs by sibling analogy; report filed->LANDED as a cohort metric | 1 | 1 | 2 | 1 | 1 | **6** |

**Winner: A.** Finding 2 decides it, and git27 is the negative control the
git35 row lacked: same wave, same fused relay, but a payload that quoted a
freeze and no reset — so 88.81 % of the row's life collapses into one leg
that cannot distinguish "waited 2.5 h to be picked up" from "wrote for
2.5 h". git35's payload-quoted reset (4585 s filed->pickup) proves the quote
habit works when present; git27 proves its absence is unrecoverable (branch
pruned, board gitignored, `notes_of` drops `at`). B is the same discipline
on the post-READY side and is sibling-proven for this exact row (954 s
point, 786 s queue, 168 s tail). C/D are the audit discipline this file
runs; E is refuted by Findings 1, 2, 3 and 5.

### First executable step (follow-up builder row)

On the next wave-freeze brief, require every study payload header to print:
seat | row id | filed stamp (row-id decode) | branch-reset/pickup second (or
ABSENT with reason) | wall freeze second | content commit sha + insertions |
then the freeze line prints: relayed SEEN/READY second or CENSORED | squash
sha + committer clock (offset-converted) | hub LANDED second | filed->pickup |
pickup->freeze | freeze->relay | READY->LANDED point with bound |
READY->squash | squash->LANDED | first-try carriers (commit count, path log,
blob equality, ancestor check). Checks: no leg blends two clocks without
naming both; legs sum to filed->LANDED; a censored row is named, never
averaged; no squash clock is labelled READY->LANDED; the payload's own
quote lines are greppable after landing; the brief CHECK and freshness
checker pass; the full suite is green.

## Sources (>=5 dated; tool 60 d / method 2 y per `tools/study_freshness_check.py:4-8`)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | This row's fill10 brief — ten done seconds, wave window 21:43:03-21:43:23Z, git27 done 21:43:05Z + SEEN+READY 21:27:11Z, OPEN=0 probe 21:44:02Z, scoped landed >=971 | 2026-12-12 | row `t_26121221463990c254` brief | tool (60 d) | E1/E6/E7/E10/E12; wave-table hub columns; always labelled B |
| S2 | Subject squash replay in-clone (committer clock converted from `-05:00`, parent, child, file, blob, row id, ancestor check) | 2026-12-12 | `afad9e01a294f7fa249e5281fad6a3ce1d13aa56` (`git show`/`git rev-parse` this run) | tool (60 d) | E4/E5; Findings 1, 4, 6 |
| S3 | Subject payload's own content-commit + freeze + READY quotes (content `764940b` 543 insertions, wall freeze 21:23:38Z, READY line) | 2026-12-12 | `studies/git27-wave212-landing-1212.md:496-535` | tool (60 d) | E9; Findings 2, 3; winner A |
| S4 | Same-wave sibling ladder + fused-relay bound + arrival-order test (git27 row: 954/786/168 s) | 2026-12-12 | `studies/git35-wave228-landing-1212.md:204-266` (git27 row `:237`) | method (2 y) | Wave position; Findings 1, 5, 7; re-verified vs E11 replay |
| S5 | Same-wave sibling cross-check rows for git27 (squash `afad9e0`, done 21:43:05Z, lag 168 s, filed->LANDED 10429 s) | 2026-12-12 | `studies/git11-wave228-landing-1212.md:184`; `studies/git42-wave228-landing-1212.md:47` | method (2 y) | E7 cross-check; Findings 1, 5 |
| S6 | The 10-commit wave-228 squash run replayed this run (contiguity, parent/child of subject, committer stamps) | 2026-12-12 | `git rev-list --first-parent --reverse c8da6f9^..c059b23` -> 10 commits; subject 2nd | tool (60 d) | E11; Findings 3, 5 |
| S7 | Note/push code re-read this run (at-drop, BURST-404 path, SEEN->READY order, opencode.json exclusion) | 2026-12-12 | `burst/supervisor.py:102-106,474,520,537-538`; `.gitignore:8` | tool (60 d) | E3/E6/E13; Findings 1, 3, 6 |
| S8 | Row-id decode convention (filing = first 12 digits YYMMDDHHMMSS UTC) | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:147` | method (2 y) | E1; chain origin |
| S9 | Same-seat predecessor studies (tier-per-cell table, commit->LANDED point vs READY->LANDED bracket) | 2026-12-12 | `studies/git27-wave204-landing-1212.md`; `studies/git27-wave175-landing-1212.md` | method (2 y) | Prior work 2; winner D |

Dated sources inside their class: S1-S9 = 9. Proven math (flagged, any age,
not counted): interval subtraction on one clock; leg share = leg / sum of
disjoint legs on one row; mean/range of one ladder; order test = absence of
inversions between two total orders paired by row id; cadence = span/seats.

## Risks and open questions

- **The hub done seconds and the relayed READY seconds stay B until a board
  note quote lands.** If a later board read contradicts E7 (21:43:05Z) or E6
  (21:27:11Z), the 954 s point, the ladder position and every share move;
  the git-measured legs (786 s relay->squash on the squash clock, blob
  identity) and the payload-quoted freeze split (9262 s / 213 s) do not
  depend on the relay except for their endpoints' labels.
- **The pre-freeze leg is tier P at its far endpoint and NIC inside.** The
  21:23:38Z freeze was recorded on the subject row's own run (E9); the
  content commit and branch are gone (E6/E9), so this file quotes rather
  than re-derives it. If that second were wrong, Finding 2's 9262 s moves —
  which is exactly why winner A asks for the quote habit to be kept and
  double-carried (payload header + freeze line).
- **The SEEN and READY seconds are relayed fused.** 954 s is the point if
  the relay names the READY second and an upper bound if it names the SEEN
  second; the SEEN->READY interval itself is not resolved here.
- **The READY sha and content commit are dead pointers.** Branch verify
  exits 128 and `764940b` is absent (E6/E9), so the gate's prefix-match
  cannot be re-verified after deletion; the land is verified instead by
  blob-equality, ancestor and single-create path log. Landed 563 vs content
  543 lines is consistent with the payload's described follow-up, not a
  proof of the tip's exact shape.
- **git11 and git45 are censored in the wave table** (E12); no pickup leg is
  relayed for any seat, so winner A's split is demonstrated as possible
  (git35) and as lost (git27), not priced cohort-wide.
- **The cadence/arrival-order readings rest on one ten-seat wave** (sibling
  census, S4). Reported as this wave's own arithmetic, not a lander law.
- **`opencode.json` is pre-existing harness state** (scope note above),
  never staged or committed here — commits add only this study file.

## FILES

studies/git27-wave228-landing-1212.md (new, this file only)

## Check lines

Recorded on this branch, 2026-12-13, each number the command's own output
(checker pass re-runs every one):

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-wave228-landing-1212.md`
  -> `49` (floor >= 5 met; S1-S9 = 9 dated sources in the Sources table).
- Freshness: `python3 tools/study_freshness_check.py studies/git27-wave228-landing-1212.md`
  -> `studies/git27-wave228-landing-1212.md: dated=9 oldest=2026-12-11 reference=2026-12-13`,
  exit 0, no STALE (all nine dated sources are 2026-12-11/12, inside 60 d).
- Stand-down: file absent + brief CHECK exit 2 (red) before writing; no
  commit adding this slug at HEAD (E0).
- Scope: `git status --short` shows only this studies file added by this
  row, plus the pre-existing unstaged ` M opencode.json` harness edit
  (never staged; excluded by design at `burst/supervisor.py:520`, 2026-12-12).
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 221.63s (0:03:41)`
  (checker sub-agent run, re-ran every check above; no code or test file
  added — this study file's CHECK + freshness tool are its tests).
- Independent numeric re-verification (this run, second pass, 2026-12-13):
  committer 21:40:17Z + subject row id; `--all --grep` -> exactly 1 commit
  for the subject row; ancestor-of-HEAD exit 0; blob `4f77c5f7` equal at
  squash and HEAD; run replay -> 10 commits, subject 2nd, parent `c8da6f9`,
  child `0ab3f99`; legs 9262 / 213 / 786 / 168 = 10429 s; READY->LANDED
  point 954 s, bound (0, 954] s; ladder 998/954/763/763/637/562/495/412 s
  (mean 698 s); squash ladder 172/168/168/166/164/161/158/157/155/150 s
  (mean 161.9 s); branch verify exit 128.

## READY line

READY burst/t_26121221463990c254 069a66fb1064 — the content commit carries
this study; this READY/check record rides on top of it. CHECK outputs are recorded in
the Check lines above and on the row's READY note beside the branch
(done-when 3). Subject-row LANDED sha, recovered by row-grep and verified
in-clone: `afad9e01a294f7fa249e5281fad6a3ce1d13aa56` (row
`t_261212184916172d24`, hub done 2026-12-12T21:43:05Z, clone committer
2026-12-12T21:40:17Z).
