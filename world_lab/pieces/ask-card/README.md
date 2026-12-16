# piece: ask-card — the single ask detail card, privacy-capped

STUDY-QUALITY 12-10 (stale info is poison). Sources dated; anything outside its window sits under History.

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16: `ls tools/test_study_door.py` -> absent, the same absence the fires and quests pieces record
(`pieces/fires/README.md`, STUDY note; `pieces/quests/README.md:7-11`). Per that precedent the note ships
inside the deliverable (this file) and the operative checks are the row CHECK, the full `node --test`
suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Build the single ask detail card (G-28) as its own piece in `world_lab/pieces/ask-card/`:
  one admin ask expanded — age at a pinned read time, state, owner where the shape carries one, its
  linked row/quest where the shape names one, and at most 80 chars of its text, truncated with the
  truncation counted. No card field ever carries a planted private string (`$` figures, email shapes,
  long text, account ids) — tested over the whole card JSON, red-first. A missing link reads
  `no reader yet`, counted; a missing/unparseable timestamp is undated, never aged 0; a truncated
  card carries `truncated=true` and the original length bucket, never the full text. Tests in
  `world_lab/test/ask-card.test.mjs`, a bench printing one JSON line with asks carded / truncated /
  undated / ms, and this README. No edit outside the row's FILES; never edit `world_lab/src/feed/`
  or `world_lab/data/` — a contract need becomes a CONTRACT ASK below.
- **BEST:** The asks-lane piece (G-15) has not landed in this checkout (measured 2026-12-16: no
  `pieces/asks*` dir, no `asks` collection in the contract, `COLLECTIONS` =
  `units/jobs/meters/machines/quests`, `src/feed/contract.js:30`), so this piece builds on the live
  asks input shape directly: the contract `Quest` record (`contract.js:40-41`:
  `{id, region, title, status, lane, assignee, difficulty, age_h}`) plus the generic ask fields the
  brief names (owner/state/created-at/linked-row) where a shape carries them. Reuse, never rebuild:
  scrub shapes from the canonical snapshot scrubber (`world_lab/tools/snapshot.py:28-50`, dated
  2026-12-16) and the deny shapes in `world_lab/test/privacy.test.mjs:10-18` — there is no exported
  JS scrub/truncate helper in `world_lab/` to import (probed 2026-12-16; hud's `cutTitle` is private
  and capped at 60, `pieces/hud/format.js:171-175`), so this piece mirrors those shapes locally and
  exports its scrubber for tests. Age conventions follow `pieces/quests/quests.mjs:23-29`
  (negative/future age clamps to 0, unknown age is `null`, never an invented 0) and the snapshot's
  own 1-decimal `age_h` (`tools/snapshot.py:163-180`). Conventions from sibling pieces: role-named
  ESM module, named exports, pure snapshot-in/plain-data-out, bench prints exactly one JSON line
  with `piece` first and guards against independent plain counts before timing
  (`pieces/quests/bench.mjs`, `pieces/movepanel/bench.mjs`).
- **DATA:** Measured from the real snapshot (`world_lab/data/snapshot/world.json`, cut
  2026-12-15T19:34:26Z, `sources.quests.at` the same) on 2026-12-16: 100 open quests (todo 67 /
  claimed 33), `age_h` present on all 100 (no timestamp field on the quest record; `age_h` is filing
  age at cut, `tools/snapshot.py:171-180`), titles 40..110 chars with 25 over 80 chars (all 25 in
  81..160), `assignee` empty on 43 and a short unit handle (max 14 chars) on 57, and zero titles
  matching any deny shape (email, `$` money, ipv4, winpath, posix-home, keyname, token — plain
  counts over the snapshot, this row). So on the live shape the expected bench counts are asks
  carded 100, truncated 25, undated 0 (every quest carries `age_h`), no-link 100 (no quest names a
  linked row, so every card reads `no reader yet`).
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `scrubText(value, cap)`:
  replace email / `$`-money (incl. €£¥) / ipv4 / winpath / posix-home / keyname / token / account-id
  shapes with `<email>`/`<money>`/… placeholders (snapshot.py shapes), then hard-cut at the cap
  (80 for ask text, the same cap for every other card string field). (2) `askCard(ask, readAt)` ->
  `{id, text, truncated, original_length_bucket, age_h, dated, state, owner, linked_row}`: text from
  `text|title|body|message` (first string), scrubbed then cut at 80 with no ellipsis (snapshot.py
  hard-cut precedent); buckets `<=80`, `81-160`, `161-320`, `>320` by the original string length;
  age from a parseable ask timestamp against the pinned read time when both parse, else the record's
  finite `age_h`, else undated (`age_h: null`, `dated: false`, never 0); state from `state|status`,
  owner from `owner|assignee|assigned_to`, link from `linked_row|linked_quest|quest_id|row_id|…`
  (string or `{id}`), all scrubbed, missing link -> `no reader yet`. (3) `buildAskCards(asks, readAt)`
  -> `{cards, counts: {asks, truncated, undated, no_link}}`, one card per input entry in input
  order, malformed entries carded empty (counted undated + unlinked), input never mutated.
  (4) `snapshotAskCards(snapshot, readAt?)` reads the live shape (`snapshot.asks` if present, else
  `snapshot.quests`), pinned default `snapshot.at` / `sources.quests.at`. (5) bench: plain-count
  guards over the real snapshot plus planted-string guards, then ms to build all cards per round.
  (6) This README with measured numbers, then the commit.
- **DONE-10/10:** (1) no field >80 chars of ask text and no planted private string in any output
  field, asserted over the whole card JSON — tests + gate G1; (2) age/state/owner/linked-row
  reconcile with the fixture exactly, missing link reads `no reader yet` counted — tests + gate G2;
  (3) missing/unparseable timestamp counted undated, never aged 0 — tests + gate G3; (4) truncation
  explicit (`truncated=true` + original length bucket, never the full text) — tests + gate G4;
  (5) bench prints one JSON line `{"piece":"ask-card",...}` with asks carded, truncated, undated,
  ms — gate G6; (6) `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"` and
  `python3 -m pytest -q` pass with no edit outside FILES — gates G7/G8. Remaining: G5 the piece
  test file, G9 this STUDY note, G10 this README, G11 the commit.

## STUDY note (fix row t_261216073239cd0a7c, before first code edit, 2026-12-16)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`), the same absence recorded by
this piece's original row (lines 7-11) and the sibling pieces (`pieces/daylight/README.md:194-223`,
`pieces/weather/README.md:7-11`). Per that precedent the note ships inside the deliverable (this
file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** (1) Reproduce with a RED node test in `../../test/ask-card.test.mjs` the phone-review
  defect — a natural account identifier `account id 987654321` passing through `scrubText`
  unchanged instead of becoming `<account>`; (2) fix only the `ACCOUNT_ID` line
  (`ask-card.mjs:48`); (3) every other test stays green and this README says in one line what was
  fixed. Nothing outside `pieces/ask-card/` and `../../test/ask-card.test.mjs` changes; the piece
  is untouched so the world keeps building on the card it already builds.
- **BEST:** The defect is real, not a review error, and it is one line. `ACCOUNT_ID`
  (`ask-card.mjs:48`) matches the keyword then ONE optional `[-_ ]` separator and then a digit, so
  a digit must directly follow `acct`/`account`; a natural identifier puts the words in between
  (`account id 987654321`, `acct-id 987654321`), the match dies at the `i`, and the two digit-only
  backstops on the same path do not catch it either: `SPACED_DIGITS` (`:49`) needs groups of four
  and `LONG_DIGITS` (`:50`) needs 12+ digits, while 9 digits leak. The fix follows the style
  already established by this same line — keyword, `[-_ ]?` separator classes, plain `\b`, no
  lookarounds (the house style; `test/privacy.test.mjs:10-18`, `tools/snapshot.py:28-50`) — by
  allowing an optional `id` word, each occurrence with its own optional separator, between the
  keyword and the digits: `(?:[-_ ]?id)*`. The group is optional and the digit is still required,
  so every existing form is unchanged (`acct_987654321`, `account 987654321`, `acct987654321` all
  still match; `accounting 5` still does not, because a word char follows the keyword and the
  keyword stays a whole word, so `accounts id 9` is deliberately NOT matched — no new shape beyond
  the id-word family is claimed). It also covers `id2` and `acct-id 9` for free. The replacement
  stays `<account>`
  (`:66`), and the scrub runs before the cut (`:84-85`), so the digits never reach any card field.
- **DATA:** Measured on this checkout 2026-12-16 (node v22.23.5, npm 10.9.9, python3 3.14.4):
  baseline `node --test test/ask-card.test.mjs` -> 11 pass / 0 fail, so the row starts green.
  Reproduction on the current line, quoted from `node -e` against the unedited piece:
  `scrubText('see account id 987654321 today')` -> `see account id 987654321 today` (unchanged,
  the leak), `scrubText('acct-id 987654321 end')` -> `acct-id 987654321 end` (unchanged, same
  family), while the two already-covered forms `id acct_987654321 end` and `id account 987654321
  end` both -> `id <account> end` — so the gap is exactly the id-word form. Callers: the piece is
  self-contained (only `bench.mjs` and `test/ask-card.test.mjs` import it; no registry, engine or
  feed wiring), and both existing account plants in those two files are one-word forms, so no
  expected value moves. The live snapshot sweep stays clean: 0 of 100 quest titles match any
  account shape (`test/ask-card.test.mjs:296`, bench guard 2), so card counts on real data cannot
  change.
- **PLAN:** TDD, the fix line watched RED first. (1) Add one new test (no existing test is edited)
  in `../../test/ask-card.test.mjs` asserting the natural form scrubs whole — `see <account> today`
  from `see {natural} today`, the same via a full `askCard` with the digits absent from the whole
  card JSON, the `acct-id`/`id2` variants, and the false-positive guards that must NOT match
  (`accounting 5`, `the accounting ledger id list`, `the account id is unknown` with no digits).
  Watch it RED on the current line. (2) Change only
  `ask-card.mjs:48` to allow the optional separator-led `id` word. Watch it GREEN. (3) Re-run the
  file, then the full `node --test "test/*.test.mjs"` suite and `python3 -m pytest -q`. (4) Record
  the one-line fix in this README (History) and add this row's gates G13-G15 to `GATES.md`.
- **DONE-10/10:** (1) the new test is RED on the old line and GREEN on the fix, both watched;
  (2) the old-line revert is re-watched RED (the test can catch the defect it was written for);
  (3) `node --test test/ask-card.test.mjs` passes 12/12; (4) the full `node --test
  "test/*.test.mjs"` suite passes `# fail 0`; (5) `python3 -m pytest -q` passes; (6) the piece
  bench still prints one JSON line with unchanged snapshot counts (`bench.mjs` guards green);
  (7) this README's History carries the one-line fix and the study note is on disk before the first
  code edit; (8) no file outside the brief's `FILES` is edited (`git show --name-only` after the
  commit lists only the piece dir and the test file). Remaining: G13-G15 in `GATES.md` and the
  commit.

## STUDY note (phone review fix t_2612161012276cbc76, before first code edit, 2026-12-16)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`), the same absence recorded
by this piece's original row (lines 7-11) and the first fix row (lines 75-82). Per that precedent
the note ships inside the deliverable (this file) and the operative checks are the row CHECK, the
full `node --test` suite and `python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Fix, and only fix, the phone-review defect this row names: the widened `ACCOUNT_ID`
  (`ask-card.mjs:49`) still lets the punctuated spellings of the very shape it was added for through
  unscrubbed — `account id: 987654321`, `account_id=987654321`, `account id - 987654321` and
  `account id  987654321` (two spaces) — so `scrubText` hands the digits back and `askCard` writes
  them into the card's `text`/`state`/`owner`/`linked_row`/`id`. Reproduce it with a node test in
  `../../test/ask-card.test.mjs` that is RED on the current line, fix the one line, watch it GREEN.
  Every other test stays green; this README says in one line what was fixed.
- **BEST:** The defect is real (reproduced below) and it is one line, for the two reasons the row's
  own note names: `(?:[-_ ]?id)*` cannot step over `:` or `=`, and the trailing `[-_ ]?` admits only
  ONE `-`/`_`/space before the digits; `SPACED_DIGITS`/`LONG_DIGITS` do not cover it either (groups
  of four digits / 12+ digits, while 9 digits leak). The fix stays in this line's established style
  — keyword, separator classes, plain `\b`, no lookarounds (the house style) — by letting any run of
  the separator/punctuation chars `[-_ =:]` sit between the keyword, the optional `id` word and the
  digits: `\b(?:acct|account)[-_ =:]*(?:id[-_ =:]*)?\d[\w-]*`. A digit is still required after the
  run and the keyword stays a whole word, so every existing form is unchanged, every false-positive
  guard stays untouched (`the accounting ledger id list`, `accounting 5 units`, `the account id is
  unknown`) and `accounts id 9` is still deliberately not matched — no new shape beyond the
  separator-run family is claimed. The same run also closes the keyword-level spellings of the same
  mechanism (`acct=987654321`, `account: 987654321`), which the old line missed for the identical
  reason. The replacement stays `<account>` and the scrub still runs before the cut, so the digits
  never reach any card field.
- **DATA:** Measured on this checkout 2026-12-16 (node v22.23.5): baseline
  `node --test test/ask-card.test.mjs` -> 12 pass / 0 fail, so the row starts green. Reproduction
  against the unedited piece, quoted from `node -e`: `scrubText('see account id: 987654321 today')`,
  `scrubText('fix account_id=987654321 now')`, `scrubText('log account id - 987654321 done')` and
  `scrubText('log account id  987654321 done')` each return their input unchanged (the leak), while
  the already-covered `scrubText('see account id 987654321 today')` -> `see <account> today`; a full
  `askCard` with the four spellings planted into `id`/`text`/`state`/`owner`/`linked_row` keeps
  `987654321` in every one of those fields. The candidate line probed against all 8 existing forms,
  the 4 named spellings, the same-family keyword-level forms and 4 negative guards: all correct;
  0 of 100 snapshot quest titles match it (`data/snapshot/world.json`), so card counts on real data
  cannot change. Callers: the piece is self-contained (only `bench.mjs` and
  `../../test/ask-card.test.mjs` import it; no registry, engine or feed wiring) and both existing
  account plants in those files are the one-word `acct_987654321` form, so no expected value moves.
- **PLAN:** TDD, the fix line watched RED first. (1) Add one new test (no existing test is edited)
  in `../../test/ask-card.test.mjs` asserting the four punctuated spellings scrub whole — and stay
  absent from the whole card JSON through a full `askCard` — plus the same-family keyword-level
  forms and the false-positive guards that must NOT match. Watch it RED on the current line.
  (2) Change only the `ACCOUNT_ID` line (`ask-card.mjs:49`) to the separator-run form. Watch it
  GREEN. (3) Re-run the file, then the full `node --test "test/*.test.mjs"` suite, `bench.mjs` and
  `python3 -m pytest -q`. (4) Record the one-line fix in this README (History) and add this row's
  gates to `GATES.md`.
- **DONE-10/10:** (1) the new test is RED on the old line and GREEN on the fix, both watched; (2)
  the old-line revert is re-watched RED (the test catches the defect it was written for); (3)
  `node --test test/ask-card.test.mjs` passes 13/13; (4) the full `node --test
  "test/*.test.mjs"` suite passes `# fail 0`; (5) `python3 -m pytest -q` passes; (6) the piece bench
  still prints one JSON line with unchanged snapshot counts (`bench.mjs` guards green); (7) this
  README's History carries the one-line fix and this study note is on disk before the first code
  edit; (8) no file outside the brief's FILES is edited (`git show --name-only` after the commit
  lists only the piece dir and the test file). Remaining: this row's gates in `GATES.md` and the
  commit.

## STUDY note (phone review fix t_261216152050ae5698, before first code edit, 2026-12-16)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent, the same absence recorded by this piece's earlier rows (lines 7-11, 75-82,
137-143). Per that precedent the note ships inside the deliverable (this file) and the operative
checks are the row CHECK, the full `node --test` suite and `python3 -m pytest -q`.

- **ASKS:** Fix, and only fix, the phone-review defect this row names: repeated `id` words between
  the account keyword and the digits — `account id id 987654321`, `account_id-id-987654321` and
  longer runs — no longer scrub because the optional group accepts at most one `id`, so the digits
  reach `askCard` fields. Reproduce with a RED node test in `../../test/ask-card.test.mjs`, fix the
  one `ACCOUNT_ID` line, watch it GREEN, keep every other test green, and say in one line in this
  README what was fixed. The lead's FIX asks that the whole `world_lab` suite be green on the
  runner: re-run the exact CI check (`npm ci --ignore-scripts` then `node --test "test/*.test.mjs"`)
  after the change, with a fresh install.
- **BEST:** The defect is real and one character: `(?:id[-_ =:]*)?` (`ask-card.mjs:50`) repeats at
  most once, while the removed `(?:[-_ ]?id)*` accepted repeated `id` tokens. Changing only `?` to
  `*` — `\b(?:acct|account)[-_ =:]*(?:id[-_ =:]*)*\d[\w-]*` — keeps the established house style
  (keyword, separator class, plain `\b`, no lookarounds; `test/privacy.test.mjs:10-18`,
  `tools/snapshot.py:28-50`), keeps every existing form unchanged (`acct_987654321`,
  `account id: 987654321`, `account_id=987654321`, `acct: 987654321`), keeps the false-positive
  guards untouched (`accounting 5 units`, `the accounting ledger id list`, `the account id is
  unknown`), and still requires a digit, so the run only admits the `id`-word family. The
  replacement stays `<account>` and scrubbing still runs before the 80-char cut.
- **DATA:** Measured on this checkout 2026-12-16 (node v22.23.5, npm 10.9.9): baseline
  `node --test test/ask-card.test.mjs` -> 13 pass / 0 fail; fresh `npm ci --ignore-scripts` then
  `node --test "test/*.test.mjs"` -> 1146 pass / 0 fail (so the base branch is green; rounds
  before this one must have carried an environment or test defect, and the exact check is re-run
  after the change). Reproduction against the unedited piece, quoted from `node -e`:
  `scrubText('see account id id 987654321 today')` -> `see account id id 987654321 today` and
  `scrubText('see account_id-id-987654321 today')` -> `see account_id-id-987654321 today` (both
  leaks), while `scrubText('see account id 987654321 today')` -> `see <account> today`. Callers:
  the piece is self-contained (only `bench.mjs` and `../../test/ask-card.test.mjs` import it; no
  registry, engine or feed wiring), and no existing test pins the repeated-id form, so no existing
  expected value moves.
- **PLAN:** TDD, the fix line watched RED first. (1) Add one new test (no existing test is edited)
  in `../../test/ask-card.test.mjs` asserting repeated-`id` identifiers scrub whole to `<account>`
  (space, dash, underscore and mixed separator spellings, a three-`id` run, and through a full
  `askCard` with the digits absent from the whole card JSON), plus the false-positive guards that
  must NOT match. Watch it RED on the current line. (2) Change only the `?` to `*` in the
  `ACCOUNT_ID` line (`ask-card.mjs:50`). Watch it GREEN. (3) Re-run the file, then the exact CI
  check `npm ci --ignore-scripts && node --test "test/*.test.mjs"`, `bench.mjs`, and
  `python3 -m pytest -q`. (4) Record the one-line fix in this README (History) and this row's
  gates in `GATES.md`.
- **DONE-10/10:** (1) the new test is RED on the old line and GREEN on the fix, both watched; (2)
  the old-line revert is re-watched RED (the test catches the defect it was written for); (3)
  `node --test test/ask-card.test.mjs` passes 14/14; (4) the exact CI check — fresh
  `npm ci --ignore-scripts` then `node --test "test/*.test.mjs"` — passes `# fail 0`; (5)
  `python3 -m pytest -q` passes; (6) the piece bench still prints one JSON line with unchanged
  snapshot counts (`bench.mjs` guards green); (7) this README's History carries the one-line fix
  and this study note is on disk before the first code edit; (8) no file outside the brief's
  `FILES` is edited (`git show --name-only` after the commit lists only the piece dir and the
  test file). Remaining: this row's gates in `GATES.md` and the commit.

## STUDY note (phone review fix t_261216195054fd558d, before first code edit, 2026-12-16)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout it is
absent (`tools/` holds only `study_freshness_check.py`), the same absence recorded by this piece's
earlier rows (lines 7-11, 75-82, 137-143, 197-202). Per that precedent the note ships inside the
deliverable (this file) and the operative checks are the row CHECK, the full `node --test` suite and
`python3 -m pytest -q`; no claim is made that the named door test passes.

- **ASKS:** Fix, and only fix, the phone-review defect this row names: the widened `ACCOUNT_ID`
  (`ask-card.mjs:50`) still caps the match at the first digit tail, so a repeated-id account
  identifier whose digits appear after a NON-final id word — `account id id 9 id 10` or
  `account id 100 id 200` — is only partially scrubbed and later identifier digits survive in
  every card field (id/text/state/owner/linked_row), falsifying the fix's stated invariant
  ("The whole identifier, keyword to last digit, becomes the one placeholder"). Reproduce it with a
  node test in `../../test/ask-card.test.mjs` that is RED on the current line, fix the one line,
  watch it GREEN; every other test stays green; this README says in one line what was fixed.
- **BEST:** The defect is real and one line: `(?:id[-_ =:]*)*\d[\w-]*` matches the keyword, the
  optional id words, then the FIRST digit run and stops at the next separator — `account id id 9
  id 10` matches only `account id id 9` and `account id 100 id 200` only `account id 100`. The fix
  keeps this line's house style — keyword, separator class `[-_ =:]`, plain `\b`, no lookarounds
  (`test/privacy.test.mjs:10-18`, `tools/snapshot.py:28-50`) — by allowing the separator-led
  id-word-and-digit run to repeat after the first digits:
  `(?:[-_ =:]*(?:id[-_ =:]*)*\d[\w-]*)*`. A digit still starts every run and the keyword stays a
  whole word, so every existing form is unchanged (`acct_987654321`, `account id: 987654321`,
  `account_id=987654321`, `account id id 987654321`), the false-positive guards stay untouched
  (`accounting 5 units`, `the accounting ledger id list`, `the account id id is unknown`,
  `accounts id id 9`) and no shape beyond the id-word family is claimed. The replacement stays
  `<account>` and scrubbing still runs before the 80-char cut, so no card field can carry the
  digits.
- **DATA:** Measured on this checkout 2026-12-16 (node v22.23.5): after adding the new regression
  test against the old line, `node --test test/ask-card.test.mjs` -> 14 pass / 1 fail, actual
  `see <account> id 10 today` for `account id id 9 id 10` — exactly the leaked tail. After changing
  only `ask-card.mjs:50`: the new test passes and the file passes 15/15; `node --test
  "test/*.test.mjs"` -> 1171 pass / 0 fail; `bench.mjs` still prints one JSON line with unchanged
  snapshot counts (`{"piece":"ask-card","asks_carded":100,"truncated":25,"undated":0,"no_link":100,...}`);
  `python3 -m pytest -q` -> 6163 passed, 4 skipped, 868 xfailed, exit 0. Callers: the piece is
  self-contained (only `bench.mjs` and `../../test/ask-card.test.mjs` import it; no registry,
  engine or feed wiring), so no expected value moves elsewhere.
- **PLAN:** TDD, the fix line watched RED first. (1) Add one new test (no existing test is edited)
  in `../../test/ask-card.test.mjs` asserting each spelling scrubs to `see <account> today` with no
  digit surviving, plus a full `askCard` showing the digits absent from every card field, plus the
  false-positive guards that must NOT match. Watch it RED on the old line (watched: 14 pass / 1
  fail, actual `...id 10 today`). (2) Change only `ask-card.mjs:50` to the repeating-run form.
  Watch it GREEN (watched: 15/15). (3) Re-run the file, then the full suite, the bench and the kit
  pytest suite. (4) Record the one-line fix in this README (History) and add this row's gates to
  `GATES.md`.
- **DONE-10/10:** (1) the new test is RED on the old line and GREEN on the fix, both watched;
  (2) `node --test test/ask-card.test.mjs` passes 15/15; (3) the full `node --test
  "test/*.test.mjs"` suite passes `# fail 0` (1171/1171); (4) `python3 -m pytest -q` passes
  (6163 passed); (5) the piece bench still prints one JSON line with unchanged snapshot counts;
  (6) this README's History carries the one-line fix and this STUDY note is on disk; (7) no file
  outside the brief's `FILES` is edited; (8) the row's gates G1-G4 are fully checked with evidence.

## API

`world_lab/pieces/ask-card/ask-card.mjs`:

- `TEXT_CAP` = 80, `NO_READER_YET` = `'no reader yet'`.
- `scrubText(value, cap = TEXT_CAP)` -> the value as a string with every private shape replaced by a
  placeholder (`<email>`, `<money>`, `<host>`, `<path>`, `<key>`, `<token>`, `<account>`, `<pct>`),
  hard-cut at `cap` chars. Non-strings read as `''` except finite numbers, which stringify.
- `lengthBucket(originalLength)` -> `'<=80'`, `'81-160'`, `'161-320'` or `'>320'`.
- `askCard(ask, readAt)` -> one privacy-capped card
  `{id, text, truncated, original_length_bucket, age_h, dated, state, owner, linked_row}`.
  `readAt` is an ISO string, epoch ms, or `Date` — the pinned read time; it is never defaulted to
  the wall clock. Age precedence: a parseable ask timestamp (`created_at|createdAt|timestamp|ts|at|date|created`)
  against a parseable `readAt`, rounded to 1 decimal like the snapshot's `age_h` and clamped at
  >= 0 (a future stamp reads 0 but stays dated); else the record's finite `age_h` (clamped >= 0);
  else undated — `age_h: null`, `dated: false`.
- `buildAskCards(asks, readAt)` -> `{cards, counts: {asks, truncated, undated, no_link}}`; every
  input entry is carded exactly once in input order (malformed entries become empty undated cards),
  a non-array input gives empty cards and zero counts. The input is never mutated.
- `snapshotAskCards(snapshot, readAt?)` -> `buildAskCards` over the live asks shape:
  `snapshot.asks` when it is an array, else `snapshot.quests`; pinned read time defaults to
  `snapshot.at`, then `snapshot.sources.quests.at`.

Every string field of a card is at most 80 chars: ask text is cut at 80 after scrubbing, and
`id`/`state`/`owner`/`linked_row` pass through the same scrub + 80 cap.

## Bench (measured 2026-12-16, run in world_lab/ with `node pieces/ask-card/bench.mjs`)

```
{"piece":"ask-card","asks_carded":100,"truncated":25,"undated":0,"no_link":100,"ms":1.573,"ms_per_card":0.015734,"rounds":2000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}
```

At the snapshot size (100 open quests, cut 2026-12-15) building all 100 cards takes 1.573 ms per
round in this run (same-day re-runs measured 1.878 ms, 1.983 ms and 2.112 ms under load; the JSON
shape and the guards are the contract, not the last digit). `ms` is one full batch build
(2000 rounds averaged); the counts are
the snapshot's own: 100 asks carded, 25 truncated (titles over 80 chars), 0 undated (every quest
carries `age_h`), 100 with no linked row (`no reader yet`). Before timing, the bench refuses to
print a rate unless the counts equal a plain recount over the snapshot, no deny shape survives in
the cards JSON, and no planted private string survives into a synthetic card.

## Tests

`world_lab/test/ask-card.test.mjs` (node --test): every DONE WHEN rule — exact reconcile of
age/state/owner/link/text on a rich fixture, whole-card-JSON planted-string absence (`$` figures,
email shapes, tokens, account ids, long-text markers past the cap, in text and in other fields),
truncation boundaries and buckets, undated-never-0 (missing/unparseable timestamp, unparseable
pinned time, future-stamp-is-dated-0), `no reader yet` counting, the live quest-shape fallbacks
(`title`/`status`/`assignee`/`age_h`), batch-count reconciliation against a plain recount,
malformed entries, input non-mutation, and reconciliation against the real snapshot. Test 12
(fix row t_261216073239cd0a7c) pins the natural account identifier — keyword + `id` word + digits
(`account id 987654321`, `acct-id 9`, `id2`) — scrubbing whole to `<account>` with the digits
absent from the whole card JSON, plus the false-positive guards (`accounting 5`, a bare
`account id` with no digits) that must stay unscrubbed. The planted
privates themselves are built at runtime (character-code separators, concatenated fragments) in
both the test and the bench, so no committed source line holds a literal email-shaped, $-figure,
token or account string; a source-scan test re-checks the piece sources and this test file for
such literals and fails if one returns (sent-back fix, burst_lander round 1). Test 14 (fix row
t_261216152050ae5698) pins repeated `id`-word account identifiers (`account id id ...`,
`account_id-id-...`, `acct id id id ...`) scrubbing whole to `<account>` with the digits absent
from the whole card JSON, plus the false-positive guards that stay unscrubbed.

## CONTRACT ASK

1. **The live quest shape carries no timestamp and no link.** A `Quest` (`contract.js:40-41`) has
   `age_h` (filing age at snapshot cut) but no `created_at`, and no field naming a linked row/quest,
   so on the snapshot every card's link reads `no reader yet` and age comes from `age_h`, not from a
   pinned read time. If the feed carried `created_at` and a structured link field, this piece would
   use them directly (its precedence already prefers a timestamp and any named link). Engine decides.
2. **There is no `asks` collection or asks-lane shape in the contract** (`COLLECTIONS`,
   `contract.js:30`); this piece reads `snapshot.asks` when present and falls back to
   `snapshot.quests`. If G-15 lands an asks shape with different field names, only the precedence
   lists in `ask-card.mjs` change. Engine decides.
3. **Person names in free text are not shape-detectable.** The scrubber replaces the shape-based
   privates ($ figures, emails, tokens, account ids, paths, hosts) exactly as the snapshot cut
   does; a bare name spelled out in an ask's text can only be removed upstream, where the snapshot
   scrub already allowlists fields (`tools/snapshot.py:4-7`). If the live asks feed carries raw
   text, its cut needs the same upstream scrub before this piece ever sees it. Engine decides.

## History

- 2026-12-16 (phone review fix t_261216195054fd558d): "Fixed account identifier digits leaking after a non-final id word — `ACCOUNT_ID` (`ask-card.mjs:50`) now repeats the separator-led id-word-and-digit run after the first digits (`(?:[-_ =:]*(?:id[-_ =:]*)*\d[\w-]*)*`), so `account id id 9 id 10` and `account id 100 id 200` scrub whole to `<account>`; the whole identifier, keyword to last digit, becomes the one placeholder."
- 2026-12-16 (review fix t_261216152050ae5698): "Fixed repeated `id` words leaking through unchanged — `ACCOUNT_ID` (`ask-card.mjs:50`) now repeats the separator-led `id` group (`(?:id[-_ =:]*)*`), so `account id id 987654321` and `account_id-id-987654321` scrub to `<account>`."
- 2026-12-16 (review fix t_261216073239cd0a7c): "Fixed the natural account identifier `account id 987654321` leaking through unchanged — `ACCOUNT_ID` (`ask-card.mjs:48`) now matches an optional separator-led `id` word between the keyword and the digits, so it scrubs to `<account>`."
- 2026-12-16 v1 (t_261216044742527f90): the piece landed — one privacy-capped ask detail card.
