# daylight gates (row t_261216044653740d85)

- [x] G1 deterministic periodic 24 h at 12 clock readings incl midnight/noon
  CHECK: node --test test/daylight.test.mjs
  EXPECT: ok 1 - light(t) is deterministic and periodic over 24 h at 12 clock readings incl midnight and noon
  EVIDENCE: ok 1 in node --test test/daylight.test.mjs (10 pass / 0 fail after the review hardening pass, 2026-12-16)
- [x] G2 scrub backward = same curve, no hysteresis (pure + controller + real ReplayBuffer)
  CHECK: node --test test/daylight.test.mjs
  EXPECT: ok 2 - scrubbing backward moves the light backward along the same curve (no hysteresis)
  EVIDENCE: ok 2 in node --test test/daylight.test.mjs (real ReplayBuffer seek-back identical light)
- [x] G3 LIVE frozen head = 0 idle frames; one tick renders then stops (manual clock)
  CHECK: node --test test/daylight.test.mjs
  EXPECT: ok 3 - at LIVE with a frozen head clock the light renders 0 frames over a scripted idle window; one tick renders then stops
  EVIDENCE: ok 3 in node --test test/daylight.test.mjs (60 s idle = 0 frames; one tick = 1 frame then stops)
- [x] G4 NaN/out-of-range clamps, never throws, never NaN angles
  CHECK: node --test test/daylight.test.mjs
  EXPECT: ok 4 - NaN and out-of-range clock input clamps to a valid light, never throws, never emits NaN
  EVIDENCE: ok 4 in node --test test/daylight.test.mjs (NaN/junk -> midnight, finite extremes finite)
- [x] G5 bench prints one JSON line with scrub frames, ms/light, idle frames
  CHECK: node pieces/daylight/bench.mjs
  EXPECT: {"piece":"daylight"
  EVIDENCE: bench {"piece":"daylight","scrub_seeks":49,"frames":49,"idle_frames":0,"ms":0.005862,...} (2026-12-16, reruns ms 0.0035-0.0084; invalidations==frames guarded in bench and test 3)
- [x] G6 full node suite + pytest pass, no edit outside FILES
  CHECK: npm ci --ignore-scripts && node --test "test/*.test.mjs" && python3 -m pytest -q
  EXPECT: pass
  EVIDENCE: node suite 652 pass / 0 fail; pytest 6152 passed, 4 skipped, 868 xfailed (2026-12-16)
- [x] G7 rig applies light to real three lights headless; junk light refused
  CHECK: node --test test/daylight.test.mjs
  EXPECT: ok 8 - createDaylightRig applies the light to real three.js lights with no renderer
  EVIDENCE: ok 8 in node --test test/daylight.test.mjs (real three lights, no renderer)
- [x] G8 fractional seekable window (width 1-2 ms): journalBounds terminates at the first seekable edge, no repeated probe
  CHECK: node --test test/daylight.test.mjs
  EXPECT: ok 11 - journalBounds terminates for a fractional seekable window of width between 1 and 2 ms
  EVIDENCE: ok 11 in node --test test/daylight.test.mjs (11 pass / 0 fail; RED 10 pass / 1 fail on the old line, re-checked by revert; full node suite 1020 pass / 0 fail; pytest 6152 passed, 4 skipped, 868 xfailed, 2026-12-16)
