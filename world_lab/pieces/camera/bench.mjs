// Bench for piece camera: one JSON line {"piece": "camera", ...}.
//
// Two things are measured on the real snapshot (regions from the layout piece):
// 1. Frames for one focus move through the rest render loop: a focus tween of
//    FOCUS_STEPS steps must render exactly FOCUS_STEPS frames and then stop, with
//    0 further frames over a simulated idle minute. This is guarded, not assumed:
//    the bench throws instead of printing numbers if the frame count or the final
//    pose is wrong.
// 2. Focus moves per ms (and tween steps per ms) for a full cycle over all 10
//    regions: plan a focus, step it to completion, repeat until at least MIN_MS
//    of timed work, after a warmup cycle.
// Every region's focus plan is also guarded to end exactly on its layout-rect centre
// before any timing is printed.
//
// Run: node pieces/camera/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { createCameraController, createCameraState, planFocus } from './camera.mjs';
import { layout } from '../layout/layout.mjs';
import { createManualClock, createRenderLoop } from '../rest/rest.js';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const laid = layout(snap);
if (laid.regions.length !== 10) throw new Error(`bench broken: expected 10 regions, got ${laid.regions.length}`);

const FOCUS_STEPS = 24;
const MIN_MS = 250;
const round3 = (x) => Math.round(x * 1000) / 1000;

// Guard: every region focus ends exactly on its rect centre (rect y -> ground z).
const start = createCameraState();
for (const rect of laid.regions) {
  const plan = planFocus(start, rect, { steps: FOCUS_STEPS });
  const end = plan.at(FOCUS_STEPS);
  if (end.target.x !== rect.x + rect.w / 2 || end.target.z !== rect.y + rect.h / 2) {
    throw new Error(`bench broken: focus for ${rect.id} does not end on its rect centre`);
  }
}

function benchFocusFrames() {
  const clock = createManualClock({ frameMs: 20 });
  let controller;
  const loop = createRenderLoop({
    requestFrame: clock.requestFrame,
    cancelFrame: clock.cancelFrame,
    render: () => { controller.step(); return controller.moving; },
  });
  controller = createCameraController(createCameraState(), { renderLoop: loop });
  const rect = laid.regions.reduce((a, b) => (b.w * b.h > a.w * a.h ? b : a));
  controller.focus(rect, { steps: FOCUS_STEPS });
  const ran = clock.runUntilIdle();
  clock.advance(60000);
  const idleFrames = clock.runFrame();
  const frames = loop.framesRendered;
  const finalTarget = controller.state.target;
  loop.destroy();
  if (ran !== FOCUS_STEPS || frames !== FOCUS_STEPS || idleFrames !== 0) {
    throw new Error(`bench broken: one focus move rendered ${frames} frames (ran ${ran}, idle ${idleFrames}), expected ${FOCUS_STEPS} then 0 at rest`);
  }
  if (finalTarget.x !== rect.x + rect.w / 2 || finalTarget.z !== rect.y + rect.h / 2) {
    throw new Error(`bench broken: focus move ended at ${finalTarget.x},${finalTarget.z}, not the ${rect.id} centre`);
  }
  return { framesForOneFocusMove: frames, idleFramesAfterMove: idleFrames };
}

// One full focus move through a controller (plan + step to completion), no render loop.
function driveCycle(controller) {
  let moves = 0;
  let steps = 0;
  for (const rect of laid.regions) {
    controller.focus(rect, { steps: FOCUS_STEPS });
    moves += 1;
    while (controller.moving) { controller.step(); steps += 1; }
  }
  return { moves, steps };
}

const timedController = createCameraController(createCameraState());
driveCycle(timedController); // warmup, results discarded
let moves = 0;
let steps = 0;
const t0 = performance.now();
let elapsed = 0;
while (elapsed < MIN_MS) {
  const cycle = driveCycle(timedController);
  moves += cycle.moves;
  steps += cycle.steps;
  elapsed = performance.now() - t0;
}

const frames = benchFocusFrames();
console.log(JSON.stringify({
  piece: 'camera',
  regions: laid.regions.length,
  units: snap.units.length,
  focus_steps: FOCUS_STEPS,
  frames_for_one_focus_move: frames.framesForOneFocusMove,
  idle_frames_after_move: frames.idleFramesAfterMove,
  moves_per_ms: round3(moves / elapsed),
  steps_per_ms: round3(steps / elapsed),
}));
