# piece: journal-bookmarks — named journal bookmarks over the replay journal

Fixed (phone-review row t_2612161042346c78a8): goto() now reports 'mismatch' whenever the state time
and the mark's recorded time disagree — including a null on either side (a state at that seq that
carries no time at all, or a mark whose recorded time is null) — instead of silently answering
'found' and handing the admin the journal's state, the silent wrong seek its own docstring refuses.

## What this piece is

A pure in-memory store over any object that speaks the replay piece's reader API (`seq`,
`oldestSeq`, `at(seq)`), with add/list/goto/delete and a plain-data serialise/parse pair: a mark
names a seq, records the time of the state at that seq, and goto seeks exactly that state through
`at(seq)`. It never writes the journal and never holds a copy of it. See the file header of
`journal-bookmarks.mjs` for the full contract and `STUDY-fix.md` for this fix row's study note.

## The fix, in detail

One line plus one docstring sentence, and nothing else:

- the guard `journal-bookmarks.mjs:282` is now `if (stateTime !== bookmark.time)` — the two times
  agree exactly when they are equal, so a null on either side reads as the disagreement the
  docstring names, never as a FOUND;
- `world_lab/test/journal-bookmarks.test.mjs` carries the RED-first tests for both sides (a state
  that carries no time with a mark that recorded one, across the `{seq:n}`, `{at:null}` and `null`
  dialects; and a mark parsed with `time: null` against a state that carries one) plus the
  agreement side that must keep answering 'found' (a dialect whose states carry no `at`, so the
  mark and the state both hold a null time);
- the fix row's gates, with the quoted RED and GREEN evidence, are appended in `GATES.md` under
  `# W-world-fix (row t_2612161042346c78a8)`.

## Tests

`world_lab/test/journal-bookmarks.test.mjs` (node:test). Run the whole world:

```
cd world_lab && node --test "test/*.test.mjs"
```