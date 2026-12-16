# rest: render only on change (0 frames at rest and when hidden)

The render-loop controller every scene of the world uses. It renders on demand — a
dirty flag set by a delta, a hover or a camera move — animates only while something
animates, and stops when the document is hidden or the canvas is off screen. At rest
it schedules nothing, so 60 s of no change renders 0 frames.

## Fix (row t_261216075235cdb0cf, PHONE-REVIEW)

Fixed: a render that returned true asked for another frame without recording it, so a hide/off-screen block (between frames, or raised during that very render) cancelled the pending frame and stranded the animation; the requested frame is now remembered, survives the block as the catch-up frame, and is still dropped by an explicit `setAnimating(false)` (rest.js).

## STUDY note (FIRST-GO, five parts, written before the first code line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 (reader probe): `tools/` holds only `study_freshness_check.py`, so that door file is absent —
the same absence recorded by sibling rows (`world_lab/pieces/fires/GATES.md` gate G9). Per that precedent
the note ships inside this deliverable and the operative checks are the row CHECK, the full `node --test`
suite, `python3 -m pytest -q` and the gates in `GATES.md`; no claim is made that the named door test passes.

- **ASKS:** Build the render-loop controller piece in `world_lab/pieces/rest/`: render on demand (dirty
  flag from a delta, hover or camera move), animate only while something animates, stop when
  `document.visibilityState` is hidden or the canvas is off screen (IntersectionObserver). Tests with a
  fake requestAnimationFrame and fake timers for every rule (0 frames in 60 s idle; one delta renders
  exactly its animation's frames then stops; hidden renders 0 and catches up in one frame), a bench
  printing one JSON line for a scripted 60 s scenario (idle, 3 deltas, hidden 10 s), and this README.
  No edit outside the row's FILES; a contract change goes under CONTRACT ASK below, never into
  `src/feed/` or `data/`.
- **BEST:** No existing render loop to extend (measured 2026-12-16: zero hits for
  `requestAnimationFrame`/`IntersectionObserver`/`visibilitychange`/`setAnimationLoop` in `world_lab/`,
  `superleader/`, `tools/`; `dirty` hits are git worktree state only) — build the scheduler new, around
  the existing delta boundary (`applyDelta` returns a new snapshot a renderer can compare by reference,
  `src/feed/apply.js:1-3,12`). The canonical pattern, verified 2026-12-16 against the exact versions we
  run: three.js 0.186 manual's on-demand example (`renderRequested` flag, schedule-if-not-requested,
  clear the flag at render entry, r186 tag on GitHub) and MDN `requestAnimationFrame` (one-shot;
  re-request inside the callback; cancel by latest id; the timestamp argument is the frame clock),
  `visibilitychange` / Page Visibility API (hidden is the last reliably observable point to stop work),
  and `IntersectionObserver` (async intersection vs viewport; covers a canvas hidden by a route change
  in a visible document, which visibility events never see). Manual rAF rather than
  `renderer.setAnimationLoop`: three recommends the loop for XR compatibility, but for plain on-demand
  rendering the manual example uses rAF, and rAF gives explicit cancel + coalescing (three 0.186
  `WebGLRenderer.setAnimationLoop`, docs of the version in `package.json:19`).
- **DATA:** Real snapshot `world_lab/data/snapshot/world.json` (schema `b4l-world/1`, cut
  2026-12-15T19:34:26Z): 77 units, 239 jobs, 76 meters, 5 machines, 100 open quests, 10 regions —
  the frame count of this piece does not depend on payload size (it counts frames, not records), so the
  bench scenario is scripted in simulated time instead: 60 s total, idle stretches, 3 deltas, a 10 s
  hidden stretch. Sources dated: MDN pages above (modified 2026-08-21 … 2026-10-26, fetched
  2026-12-16 — inside the 60-day FAST window for API behaviour changes); three.js r186 tag sources
  (the version pinned in `package.json`, so current by definition); WebGLFundamentals animation lesson
  (undated — method, not versioned behaviour). One unverified point goes in the README API notes:
  whether Tauri webview minimize/occlusion maps to `visibilitychange` identically across platforms was
  not confirmed in any source fetched — the controller gates on both visibility and intersection so
  either signal alone stops rendering.
- **PLAN:** TDD, one rule at a time, each test watched red first. (1) `createRenderLoop({render, ...env})`
  with injectable `requestFrame`/`cancelFrame`, visibility and intersection sources: `invalidate()`
  coalesces into one scheduled frame; the tick clears dirty before rendering so an invalidate during
  render queues exactly one more frame; continuation = render returned true, or the animating flag is
  still set. (2) `setAnimating(bool)` for finite tweens (a delta starts one, render ends it); when
  neither dirty nor animating, nothing is scheduled and the clock resets, so the next frame's `dt` is 0
  (`dt` otherwise = frame delta clamped to `maxDeltaMs`, default 100). (3) Hidden or off-screen: cancel
  any pending frame, keep dirty, render nothing; on show/return, schedule the single coalesced
  catch-up frame. (4) `createManualClock()` — the deterministic fake rAF both tests and bench drive
  (settle what browsers do: callbacks queued during a frame run on the next). (5) `browserEnv({document,
  element})` wiring real `document.visibilityState` + IntersectionObserver into the same env shape.
  (6) `destroy()` cancels, unsubscribes, and makes every later call a no-op. bench + README numbers, then
  the commit.
- **DONE-10/10:** (1) 60 s idle = 0 frames — test + gate G1; (2) one delta renders exactly its
  animation's frames then stops, both by render-returns-true and by the animating flag — test + G2;
  (3) hidden renders 0 whatever arrives and catches up in exactly one frame on show, and likewise
  off-screen via IntersectionObserver — tests + G3/G3b; (4) `node pieces/rest/bench.mjs` prints one
  JSON line `{"piece":"rest",...}` with the frame count of the scripted 60 s scenario — gate G5;
  (5) `npm ci` + full `node --test "test/*.test.mjs"` and `python3 -m pytest -q` pass, no file outside
  FILES touched — gates G6–G8. Coalescing, dt clamping/reset, destroy and error paths each have their
  own test (gate G4).

## API

```js
import { createRenderLoop, createManualClock, browserEnv } from './rest.js';

const loop = createRenderLoop({
  render(info) { /* draw one frame; return true while still animating */ },
  ...browserEnv({ element: canvas }),   // real document + IntersectionObserver wiring
  maxDeltaMs = 100,                      // dt clamp (ms)
});
loop.invalidate();        // a delta, hover or camera move: schedules the one frame that draws it
loop.setAnimating(true);  // a finite tween starts: frames run until render settles / flag cleared
loop.framesRendered; loop.pending; loop.dirty; loop.animating; loop.hidden; loop.onScreen;
loop.stats();             // { framesRendered, invalidations, coalesced }
loop.destroy();           // cancel pending frame, unsubscribe listeners; later calls are no-ops
```

- **At rest, nothing is scheduled.** A frame exists only while work is pending: `invalidate()` sets
  the dirty flag and schedules at most one frame; further invalidations before it fires coalesce into
  that same frame (`stats().coalesced` counts them). The tick clears dirty *before* calling render,
  so an invalidate issued during render (a settling control) queues exactly one more frame.
- **Animating only while something animates.** Continuation is `render(...) === true`, the animating
  flag still set, or dirty work raised during render — whichever the scene uses. A frame requested by
  a render returning true is remembered, so a hide/off-screen block (between frames, or raised during
  that very render) keeps it and the catch-up frame on show resumes the animation; `setAnimating(false)`
  ends the animation and drops the remembered request, so nothing chases a cancelled tween. When no
  continuation holds, the loop schedules nothing and resets its clock: the next run's first frame has
  `dt = 0`, as does every run's first frame. Inside a continuous run `dt` is the frame delta, clamped
  to `maxDeltaMs`. `setAnimating(false)` also cancels a pending frame when no dirty work waits; a
  pending dirty frame still draws once.
- **Hidden or off-screen renders 0 frames, whatever arrives.** Becoming hidden (document
  `visibilityState`) or off-screen (IntersectionObserver on the canvas — this also covers a canvas
  hidden by a route change in a *visible* document, which visibility events never see) cancels any
  pending frame but keeps the dirty/animating work and a render's remembered next-frame request.
  Invalidations arriving while blocked only record
  work. On becoming visible/on-screen the loop schedules **one** coalesced catch-up frame with
  `dt = 0` (no jump by the hidden stretch). A frame that races a hide draws nothing and keeps its work.
- **Errors stop the loop, not silently retry it.** If render throws, the exception propagates to the
  frame host, the failed frame is not counted, animating is cleared, and nothing is re-armed; the
  next `invalidate()` starts the loop again with `dt = 0`.
- **Injected environment.** `requestFrame`/`cancelFrame` default to the global rAF pair (construction
  throws a `TypeError` when the host has none and none was injected); `isHidden`/`isOnScreen` are
  live polls checked as a backstop, `onVisibilityChange`/`onIntersectionChange` register listeners
  returning unsubscribe functions that `destroy()` calls. `setHidden(bool)`/`setOnScreen(bool)` are
  the same transitions for headless harnesses that poll on their own schedule.
- **`createManualClock({frameMs})`** is the deterministic fake rAF the tests and bench drive:
  `requestFrame`/`cancelFrame`, `runFrame()` (callbacks queued during a frame run on the next, as in
  a browser), `advance(ms)` (time passes, nothing fires — idle/hidden stretches), `runUntilIdle(n)`
  (frames are run until nothing is pending; throws rather than spin on a never-settling animation).
- **`browserEnv({document, window, element, IntersectionObserver})`** builds the env for a real
  webview: rAF from `window`, hidden from `document.visibilityState`, on-screen from an
  IntersectionObserver (threshold 0) on `element`. No element means no intersection gate; an element
  with no IntersectionObserver available throws instead of silently never gating. Unverified point:
  whether a minimized/occluded Tauri webview reports `visibilitychange` identically across platforms
  was not confirmed in any source fetched for this row — the loop gates on both signals, so either
  one alone stopping the render is enough. (If a frame was already queued when a poll first sees
  a hide, that tick draws nothing, syncs the internal flags from the polls, and the late visibility
  event then schedules the catch-up as a normal transition.)

## Bench (measured, scripted 60 s scenario)

`bench.mjs` drives the loop on the manual clock (20 ms frames) in simulated time — frame counts do
not depend on payload, so the scenario is scripted rather than read off the snapshot: 20 s idle,
delta 1 starts a 25-frame animation, 9.5 s idle, 10 s hidden while 3 invalidations arrive
(delta + hover + camera), show (one catch-up frame), delta 3 (one static frame), idle to exactly
60 s. Measured 2026-12-16:

```
{"piece":"rest","frames_rendered":27,"simulated_ms":60000,"idle_frames":0,"hidden_frames":0,"catchup_frames":1,"deltas":3,"invalidations":5,"coalesced":2}
```

27 frames in 60 s = the 25 the one animation needed + 1 catch-up + 1 static redraw. The other
59.5 s of the minute rendered nothing, including all 10 hidden seconds.

## Tests

`world_lab/test/rest.test.mjs` (node:test, fake rAF via `createManualClock`, plus the real snapshot
for one delta test): 60 s no-change renders 0; five invalidations coalesce to one frame and
`stats()` agrees; one delta renders exactly its animation's 12 frames then stops (both stop paths —
render returning false, and the animating flag cleared inside render); hidden renders 0 whatever
arrives (invalidations and a tween) and catches up in one `dt = 0` frame, including cancelling a
pending frame on hide and driving the same behaviour through a visibility-event environment;
off-screen the same via `setOnScreen`; a render-returns-true animation survives a hide between
  frames and finishes on show, and survives a block raised during the returning render (both RED on
  the old `wantsMore` line, fixed in row t_261216075235cdb0cf — see History);
  invalidate-during-render queues exactly one more frame;
`dt` is 0 first, the frame delta while animating, clamped to `maxDeltaMs`, reset after idle;
destroy cancels/unsubscribes/no-ops and is idempotent; a throwing render propagates, stops and can
restart; constructor refusals; a snapshot delta applied through `applyDelta` draws one frame with
the new seq; the manual clock's next-frame and cancel semantics and its refusal to spin forever;
`browserEnv` against fake document/window/IntersectionObserver (visibility + intersection both
drive a real loop, destroy disconnects/removes, element-without-observer refused); plus the edges
between them: a poll-only hide racing a queued frame, a value-less visibility callback falling
back to the poll, a loop constructed hidden, destroy during render, an accepted invalidate's
return value, `setAnimating(false)` keeping a dirty frame, frame info's `now`/`animating`, a
throwing render clearing the flag, a throwing unsubscribe not stopping the others, and a window
with rAF but no `cancelAnimationFrame` degrading safely.

## CONTRACT ASK

None known yet; the piece needs no feed change (it consumes the existing snapshot/delta boundary by
reference comparison in the scene, not here).

## History

- 2026-12-16 (review fix t_261216075235cdb0cf, PHONE-REVIEW): the stranded return-true animation
  above — two tests RED on the old `wantsMore` line, both green on the fix; tests 26 -> 28, all green,
  and the bench output is unchanged.
