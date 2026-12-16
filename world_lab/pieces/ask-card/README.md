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
malformed entries, input non-mutation, and reconciliation against the real snapshot. The planted
privates themselves are built at runtime (character-code separators, concatenated fragments) in
both the test and the bench, so no committed source line holds a literal email-shaped, $-figure,
token or account string; a source-scan test re-checks the piece sources and this test file for
such literals and fails if one returns (sent-back fix, burst_lander round 1).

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
