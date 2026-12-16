import { createRenderLoop, createManualClock } from './rest.js';

// bench: a scripted 60 s on the manual clock (20 ms frames): 20 s idle, delta 1 starts a
// 25-frame animation, 9.5 s idle, hidden for 10 s while 3 invalidations arrive, then shown
// (one catch-up frame), delta 3 draws one static frame, and idle to exactly 60 s.
// Prints ONE JSON line: {"piece":"rest","frames_rendered":N,"simulated_ms":60000,...}
const clock = createManualClock({ frameMs: 20 });

let mode = 'static'; // 'static': one frame per invalidate; 'anim25': 25 frames then settle
let animFrame = 0;
const loop = createRenderLoop({
  requestFrame: clock.requestFrame,
  cancelFrame: clock.cancelFrame,
  render: () => {
    if (mode !== 'anim25') return undefined;
    animFrame += 1;
    return animFrame < 25; // true = still animating; the 25th frame settles the loop
  },
});

clock.advance(20000); // 20 s idle: nothing invalidated, nothing scheduled
const afterIdle1 = loop.framesRendered;

mode = 'anim25'; animFrame = 0;
loop.invalidate(); // delta 1
clock.runUntilIdle(); // the 25 animation frames, taking 500 ms of clock time
mode = 'static';

clock.advance(9500); // idle again, up to t=30 s
clock.runFrame();
const afterIdle2 = loop.framesRendered;

loop.setHidden(true);
clock.advance(10000); // 10 s hidden
loop.invalidate(); // delta 2 arrives while hidden...
loop.invalidate(); // ...with a hover...
loop.invalidate(); // ...and a camera move: all coalesce, none renders
clock.runFrame();
const hiddenFrames = loop.framesRendered - afterIdle2;

loop.setHidden(false);
const catchupFrames = clock.runUntilIdle(); // exactly one coalesced catch-up frame

loop.invalidate(); // delta 3
clock.runUntilIdle(); // one static frame

clock.advance(60000 - clock.now); // idle out to exactly 60 s
if (clock.now !== 60000) throw new Error(`scenario clock ended at ${clock.now} ms, expected 60000`);

console.log(JSON.stringify({
  piece: 'rest',
  frames_rendered: loop.framesRendered,
  simulated_ms: clock.now,
  idle_frames: afterIdle1 + (afterIdle2 - 25),
  hidden_frames: hiddenFrames,
  catchup_frames: catchupFrames,
  deltas: 3,
  invalidations: loop.stats().invalidations,
  coalesced: loop.stats().coalesced,
}));
loop.destroy();
