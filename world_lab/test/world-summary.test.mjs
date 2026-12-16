// The world-summary piece (world_lab/pieces/world-summary/): ONE deterministic
// status line in a fixed template (seats, open quests by stage, fires by worst
// size class, oldest silent seat / open quest / fire ages, machines loaded,
// gaps), plus the structured breakdown behind it. Missing sections flip
// exactly their slots to '?' and count one gap each; ages compute from
// per-record timestamps at the pinned read time; undated items are counted,
// never aged 0. Real snapshot at module top, the repo's test convention.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { QUEST_STATUS, firesFrom } from '../src/feed/contract.js';
import { machineWeather, loadBand } from '../pieces/weather/weather.mjs';
import { sizeOf } from '../pieces/fires/fires.mjs';
import { summaryData, renderSummary, TEMPLATE, SEAT_KINDS } from '../pieces/world-summary/world-summary.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const PIN = '2026-12-15T20:00:00Z';

// A small dated synthetic snapshot: every slot numeric, so a section removal
// visibly flips exactly its slots. at = PIN, so ages read straight off.
function synth(over = {}) {
  return {
    schema: 'b4l-world/1',
    at: PIN,
    sources: {},
    units: [
      { id: 's_work', region: 'R4', kind: 'free_seat', alive: 'working', last_seen_at: '2026-12-15T19:59:00Z' },
      { id: 's_wait_old', region: 'R4', kind: 'paid_seat', alive: 'waiting', last_seen_at: '2026-12-15T17:00:00Z' },
      { id: 's_stop', region: 'R5', kind: 'phone_seat', alive: 'stopped', last_seen_at: '2026-12-15T18:00:00Z' },
      { id: 'lead1', region: 'R10', kind: 'lead', alive: 'working' },
      { id: 'run1', region: 'R6', kind: 'runner', alive: 'waiting' },
    ],
    meters: [
      { id: 'm_red', region: 'R1', value: 9, level: 'RED', target: 't', why: 'w', seen_at: '2026-12-15T16:00:00Z' },
      { id: 'm_amber', region: 'R1', value: 5, level: 'AMBER', target: 't', why: 'w' },
      { id: 'm_green', region: 'R1', value: 1, level: 'GREEN', target: 't', why: 'w' },
    ],
    machines: [
      { id: 'mach1', region: 'R7', kind: 'server', state: 'ok', cpu_pct: 50, gpu_pct: 50, ram_free_gb: 5, ram_total_gb: 10 },
      { id: 'mach2', region: 'R7', kind: 'server', state: 'ok', cpu_pct: 100, gpu_pct: null, ram_free_gb: null, ram_total_gb: null },
      { id: 'mach3', region: 'R7', kind: 'server', state: 'ok', cpu_pct: null, gpu_pct: null, ram_free_gb: null, ram_total_gb: null },
    ],
    quests: [
      { id: 'q_todo_old', region: 'R8', title: 'old todo', status: 'todo', lane: 'free', assignee: '', difficulty: 2, age_h: 10 },
      { id: 'q_claimed', region: 'R8', title: 'claimed', status: 'claimed', lane: 'free', assignee: 'a', difficulty: 2, age_h: 999, created_at: '2026-12-15T14:00:00Z' },
      { id: 'q_blocked', region: 'R8', title: 'blocked', status: 'blocked', lane: 'free', assignee: '', difficulty: 2, age_h: 1, created_at: '2026-12-15T19:00:00Z' },
      { id: 'q_done', region: 'R8', title: 'done ancient', status: 'done', lane: 'free', assignee: '', difficulty: 2, age_h: 5000 },
      { id: 'q_undated', region: 'R8', title: 'undated todo', status: 'todo', lane: 'free', assignee: '', difficulty: null, age_h: null },
    ],
    jobs: [],
    ...over,
  };
}

const BASE_LINE = 'seats working=1 alive=2 total=3 | quests todo=2 claimed=1 blocked=1 | fires open=4 RED=1 AMBER=3 worst=RED | silent=3h | qold=10h | fold=4h | machines loaded=75% | gaps=0';

// The template shape every line must match: fixed labels, slots are numbers,
// fixed words (RED/AMBER/none), age labels, or '?'. Nothing else, ever.
const LINE_RE = /^seats working=(\?|\d+) alive=(\?|\d+) total=(\?|\d+) \| quests todo=(\?|\d+) claimed=(\?|\d+) blocked=(\?|\d+) \| fires open=(\?|\d+) RED=(\?|\d+) AMBER=(\?|\d+) worst=(\?|RED|AMBER|none) \| silent=(\?|none|\S+) \| qold=(\?|none|\S+) \| fold=(\?|none|\S+) \| machines loaded=(\?|\d+(?:\.\d)?%) \| gaps=\d+$/;

test('the snapshot line holds exactly the stated template slots and reconciles with the breakdown', () => {
  const r = summaryData(snap);
  assert.equal(TEMPLATE, 'seats working={working} alive={alive} total={total} | quests todo={todo} claimed={claimed} blocked={blocked} | fires open={open} RED={RED} AMBER={AMBER} worst={worst} | silent={silent} | qold={qold} | fold={fold} | machines loaded={loaded} | gaps={gaps}');
  assert.deepEqual(Object.keys(r), ['at', 'line', 'seats', 'quests', 'fires', 'machines', 'units', 'sections', 'gaps', 'gapCount']);
  assert.equal(r.at, '2026-12-15T19:34:26.000Z', 'pinned read time defaults to snapshot.at, normalized');
  assert.equal(
    r.line,
    'seats working=15 alive=20 total=24 | quests todo=67 claimed=33 blocked=0 | fires open=24 RED=3 AMBER=21 worst=RED | silent=? | qold=12d | fold=? | machines loaded=54.5% | gaps=0',
  );
  assert.ok(LINE_RE.test(r.line), `line matches the template shape: ${r.line}`);
  assert.deepEqual(r.sections, { units: true, quests: true, meters: true, machines: true, at: true });
  assert.deepEqual(r.gaps, []);
  assert.equal(r.gapCount, 0);

  // Independent recounts straight off the snapshot (not via the piece).
  const seats = snap.units.filter((u) => SEAT_KINDS.includes(u.kind));
  assert.deepEqual(SEAT_KINDS, ['paid_seat', 'free_seat', 'phone_seat']);
  assert.equal(r.seats.total, seats.length);
  assert.equal(r.seats.working, seats.filter((u) => u.alive === 'working').length);
  assert.equal(r.seats.waiting, seats.filter((u) => u.alive === 'waiting').length);
  assert.equal(r.seats.stopped, seats.filter((u) => u.alive === 'stopped').length);
  assert.equal(r.seats.alive, r.seats.working + r.seats.waiting);
  assert.equal(r.seats.silent, r.seats.waiting + r.seats.stopped);
  // No per-seat timestamp exists on the cut: every silent seat is undated.
  assert.equal(r.seats.silentDated, 0);
  assert.equal(r.seats.silentUndated, r.seats.silent);
  assert.equal(r.seats.oldestSilentAgeS, null);
  assert.equal(r.seats.oldestSilentAge, '?');

  const openStages = QUEST_STATUS.filter((s) => s !== 'done' && s !== 'void');
  const open = snap.quests.filter((q) => openStages.includes(q.status));
  assert.equal(r.quests.total, snap.quests.length);
  assert.equal(r.quests.open, open.length);
  for (const stage of openStages) {
    assert.equal(r.quests.byStage[stage], open.filter((q) => q.status === stage).length, stage);
  }
  assert.equal(r.quests.open, r.quests.byStage.todo + r.quests.byStage.claimed + r.quests.byStage.blocked);
  assert.equal(r.quests.dated + r.quests.undated, r.quests.open);
  assert.equal(r.quests.oldestAgeS, Math.max(...open.map((q) => q.age_h)) * 3600);
  assert.equal(r.quests.oldestAge, '12d');

  const fires = firesFrom(snap);
  assert.equal(r.fires.complete, true);
  assert.equal(r.fires.open, fires.length);
  assert.equal(r.fires.byLevel.RED, fires.filter((f) => f.level === 'RED').length);
  assert.equal(r.fires.byLevel.AMBER, fires.filter((f) => f.level === 'AMBER').length);
  assert.equal(r.fires.open, r.fires.byLevel.RED + r.fires.byLevel.AMBER);
  assert.equal(r.fires.worstLevel, 'RED');
  assert.equal(r.fires.worstSize, null, 'no fire on the cut carries a timestamp, so no size');
  assert.equal(r.fires.dated, 0);
  assert.equal(r.fires.undated, fires.length);
  assert.equal(r.fires.oldestAgeS, null);
  assert.equal(r.fires.oldestAge, '?');

  const loads = snap.machines.map((m) => machineWeather(m).load_pct).filter((v) => v !== null);
  const meanLoad = loads.reduce((a, b) => a + b, 0) / loads.length;
  assert.equal(r.machines.total, snap.machines.length);
  assert.equal(r.machines.reporting, loads.length);
  assert.ok(Math.abs(r.machines.loadPct - meanLoad) < 1e-9, 'machines loadPct is the mean of reporting loads');
  assert.equal(r.machines.loadBand, loadBand(meanLoad));
  assert.ok(r.line.includes(`machines loaded=${Math.round(meanLoad * 10) / 10}%`), 'line load is the breakdown mean at one decimal');

  assert.deepEqual(r.units, {
    total: snap.units.length,
    working: snap.units.filter((u) => u.alive === 'working').length,
    waiting: snap.units.filter((u) => u.alive === 'waiting').length,
    stopped: snap.units.filter((u) => u.alive === 'stopped').length,
  });
  assert.equal(renderSummary(snap), r.line, 'renderSummary is the line alone');
});

test('the synthetic base line is exactly the stated template with numeric slots', () => {
  const r = summaryData(synth());
  assert.equal(r.line, BASE_LINE);
  assert.ok(LINE_RE.test(r.line));
  assert.deepEqual(r.seats, {
    kinds: ['paid_seat', 'free_seat', 'phone_seat'], total: 3, working: 1, waiting: 1, stopped: 1,
    alive: 2, silent: 2, silentDated: 2, silentUndated: 0, oldestSilentAgeS: 10800, oldestSilentAge: '3h',
  });
  assert.deepEqual(r.quests, {
    total: 5, open: 4, byStage: { todo: 2, claimed: 1, blocked: 1 },
    dated: 3, undated: 1, oldestAgeS: 36000, oldestAge: '10h',
  });
  assert.deepEqual(r.fires, {
    complete: true, open: 4, byLevel: { RED: 1, AMBER: 3 }, worstLevel: 'RED',
    worstSize: sizeOf('RED', 14400), dated: 3, undated: 1, oldestAgeS: 14400, oldestAge: '4h',
  });
  assert.deepEqual(r.machines, { total: 3, reporting: 2, loadPct: 75, loadBand: 'heavy' });
  assert.deepEqual(r.units, { total: 5, working: 2, waiting: 2, stopped: 1 });
});

// ---- DONE-WHEN 2: one section removed at a time -----------------------------

test('removing the units section flips exactly its slots to ? and adds one gap', () => {
  const s = synth();
  delete s.units;
  const r = summaryData(s);
  assert.equal(r.line, 'seats working=? alive=? total=? | quests todo=2 claimed=1 blocked=1 | fires open=? RED=? AMBER=? worst=? | silent=? | qold=10h | fold=? | machines loaded=75% | gaps=1');
  assert.deepEqual(r.gaps, [{ section: 'units' }]);
  assert.equal(r.gapCount, 1);
  assert.equal(r.sections.units, false);
  assert.equal(r.seats.total, null);
  assert.equal(r.seats.working, null);
  assert.equal(r.seats.alive, null);
  assert.equal(r.seats.silent, null);
  assert.equal(r.seats.oldestSilentAgeS, null);
  assert.equal(r.seats.oldestSilentAge, '?');
  assert.equal(r.units.total, null);
  // Fires are derived from all four collections: incomplete now, never partial.
  assert.equal(r.fires.complete, false);
  assert.equal(r.fires.open, null);
  assert.equal(r.fires.byLevel.RED, null);
  assert.equal(r.fires.worstLevel, null);
  // Unaffected slots keep their numbers.
  assert.equal(r.quests.open, 4);
  assert.equal(r.machines.loadPct, 75);
});

test('removing the quests section flips exactly its slots to ? and adds one gap', () => {
  const s = synth();
  delete s.quests;
  const r = summaryData(s);
  assert.equal(r.line, 'seats working=1 alive=2 total=3 | quests todo=? claimed=? blocked=? | fires open=? RED=? AMBER=? worst=? | silent=3h | qold=? | fold=? | machines loaded=75% | gaps=1');
  assert.deepEqual(r.gaps, [{ section: 'quests' }]);
  assert.equal(r.gapCount, 1);
  assert.equal(r.quests.open, null);
  assert.deepEqual(r.quests.byStage, { todo: null, claimed: null, blocked: null });
  assert.equal(r.quests.oldestAgeS, null);
  assert.equal(r.quests.oldestAge, '?');
  assert.equal(r.fires.complete, false);
  assert.equal(r.seats.working, 1);
  assert.equal(r.machines.loadPct, 75);
});

test('removing the meters section flips exactly its slots to ? and adds one gap', () => {
  const s = synth();
  delete s.meters;
  const r = summaryData(s);
  // Meters own no slot besides the jointly-owned fires slots.
  assert.equal(r.line, 'seats working=1 alive=2 total=3 | quests todo=2 claimed=1 blocked=1 | fires open=? RED=? AMBER=? worst=? | silent=3h | qold=10h | fold=? | machines loaded=75% | gaps=1');
  assert.deepEqual(r.gaps, [{ section: 'meters' }]);
  assert.equal(r.gapCount, 1);
  assert.equal(r.fires.complete, false);
  assert.equal(r.fires.open, null);
  assert.equal(r.fires.oldestAge, '?');
  assert.equal(r.seats.oldestSilentAge, '3h');
  assert.equal(r.quests.oldestAge, '10h');
});

test('removing the machines section flips exactly its slots to ? and adds one gap', () => {
  const s = synth();
  delete s.machines;
  const r = summaryData(s);
  assert.equal(r.line, 'seats working=1 alive=2 total=3 | quests todo=2 claimed=1 blocked=1 | fires open=? RED=? AMBER=? worst=? | silent=3h | qold=10h | fold=? | machines loaded=? | gaps=1');
  assert.deepEqual(r.gaps, [{ section: 'machines' }]);
  assert.equal(r.gapCount, 1);
  assert.deepEqual(r.machines, { total: null, reporting: null, loadPct: null, loadBand: null });
  assert.equal(r.fires.complete, false);
  assert.equal(r.seats.working, 1);
});

test('removing the at section flips exactly the age slots to ? and adds one gap', () => {
  const s = synth();
  delete s.at;
  const r = summaryData(s);
  assert.equal(r.line, 'seats working=1 alive=2 total=3 | quests todo=2 claimed=1 blocked=1 | fires open=4 RED=1 AMBER=3 worst=RED | silent=? | qold=? | fold=? | machines loaded=75% | gaps=1');
  assert.deepEqual(r.gaps, [{ section: 'at' }]);
  assert.equal(r.gapCount, 1);
  assert.equal(r.at, null);
  assert.equal(r.sections.at, false);
  // Counts survive; only the ages are unknowable without a pinned read time.
  assert.equal(r.seats.oldestSilentAgeS, null);
  assert.equal(r.quests.oldestAgeS, null);
  assert.equal(r.fires.oldestAgeS, null);
  assert.equal(r.seats.working, 1);
  assert.equal(r.fires.open, 4);
  // An explicit pinned time repairs exactly this section: the gap clears.
  // The age_h-only todo quest stays undated (its born time derives from
  // snapshot.at, still absent), so qold falls to the created_at quest, 6 h.
  const repaired = summaryData(s, { at: PIN });
  assert.equal(repaired.line, 'seats working=1 alive=2 total=3 | quests todo=2 claimed=1 blocked=1 | fires open=4 RED=1 AMBER=3 worst=RED | silent=3h | qold=6h | fold=4h | machines loaded=75% | gaps=0');
  assert.equal(repaired.gapCount, 0);
  assert.equal(repaired.quests.undated, 2);
});

test('a non-array section is a gap, an empty array is present data', () => {
  const wrong = summaryData(synth({ units: 'nope' }));
  assert.deepEqual(wrong.gaps, [{ section: 'units' }]);
  assert.equal(wrong.seats.total, null);
  const empty = summaryData(synth({ units: [], quests: [], meters: [], machines: [] }));
  assert.equal(empty.gapCount, 0);
  // With no pinned read time the at section owns the age slots even when
  // there is nothing to age: '?' replaces 'none', counts stay zero.
  const emptyNoAt = synth({ units: [], quests: [], meters: [], machines: [] });
  delete emptyNoAt.at;
  const noAt = summaryData(emptyNoAt);
  assert.equal(noAt.line, 'seats working=0 alive=0 total=0 | quests todo=0 claimed=0 blocked=0 | fires open=0 RED=0 AMBER=0 worst=none | silent=? | qold=? | fold=? | machines loaded=? | gaps=1');
  assert.equal(empty.line, 'seats working=0 alive=0 total=0 | quests todo=0 claimed=0 blocked=0 | fires open=0 RED=0 AMBER=0 worst=none | silent=none | qold=none | fold=none | machines loaded=? | gaps=0');
  assert.equal(empty.fires.worstLevel, null);
  assert.equal(empty.fires.worstSize, null);
  assert.equal(empty.machines.loadPct, null, 'present machines, none reporting: no reading, not a gap');
  assert.equal(empty.machines.loadBand, 'no-reading');
});

// ---- DONE-WHEN 3: determinism and bounded length ----------------------------

test('deterministic at a pinned read time: same input twice gives the identical string', () => {
  const s = synth();
  assert.equal(summaryData(s).line, BASE_LINE);
  assert.equal(summaryData(s).line, summaryData(s).line);
  assert.deepEqual(summaryData(s), summaryData(s));
  assert.equal(summaryData(snap).line, summaryData(snap).line);
  // The pinned forms agree: ISO string, epoch ms and Date are one read time.
  const ms = Date.parse(PIN);
  assert.equal(summaryData(s, { at: PIN }).line, BASE_LINE);
  assert.equal(summaryData(s, { at: ms }).line, BASE_LINE);
  assert.equal(summaryData(s, { at: new Date(ms) }).line, BASE_LINE);
  assert.equal(summaryData(s, { at: ms }).at, summaryData(s).at);
});

test('bounded by the template: no free text ever enters the line', () => {
  const s = synth({
    units: [{ id: `seat-${'x'.repeat(5000)}`, region: 'R4', kind: 'free_seat', alive: 'waiting', why: 'z'.repeat(5000), last_seen_at: '2026-12-15T17:00:00Z' }],
    meters: [{ id: 'm', region: 'R1', value: 1, level: 'RED', target: 't', why: 'q'.repeat(5000), seen_at: '2026-12-15T16:00:00Z' }],
    machines: [{ id: 'mach', region: 'R7', kind: 'server', state: 'bad', cpu_pct: 10, gpu_pct: null, ram_free_gb: null, ram_total_gb: null, why: 'w'.repeat(5000) }],
    quests: [{ id: 'q', region: 'R8', title: 'y'.repeat(5000), status: 'blocked', lane: 'free', assignee: 'a', difficulty: 1, age_h: 3 }],
  });
  const { line } = summaryData(s);
  assert.ok(!line.includes('\n'), 'one line, always');
  for (const junk of ['xxx', 'yyy', 'zzz', 'qqq', 'www']) assert.ok(!line.includes(junk), `no record text in the line (${junk})`);
  assert.ok(LINE_RE.test(line), `line matches the template shape: ${line}`);
  assert.ok(line.length <= 200, `line length bounded by the template, got ${line.length}`);
});

// ---- DONE-WHEN 4: ages at the pinned read time, undated counted -------------

test('ages compute from timestamps at the pinned read time', () => {
  const s = synth();
  // Two hours after the cut: every dated age grows by exactly 2 h.
  const later = summaryData(s, { at: '2026-12-15T22:00:00Z' });
  assert.equal(later.seats.oldestSilentAgeS, 5 * 3600);
  assert.equal(later.seats.oldestSilentAge, '5h');
  assert.equal(later.quests.oldestAgeS, 12 * 3600, 'age_h quest ages from its derived born time');
  assert.equal(later.quests.oldestAge, '12h');
  assert.equal(later.fires.oldestAgeS, 6 * 3600);
  assert.equal(later.fires.oldestAge, '6h');
  // created_at beats a contradictory age_h: the claimed quest is 6 h old at
  // PIN (created 14:00), not 999 h, so the 10 h age_h todo stays oldest.
  assert.equal(summaryData(s).quests.oldestAgeS, 10 * 3600);
  // A timestamp in the pinned future clamps to age 0 (the hud/weather rule);
  // it is dated, so it counts as dated, and a 'now' label needs no pin drift.
  const future = summaryData(synth({
    units: [{ id: 'sf', region: 'R4', kind: 'free_seat', alive: 'waiting', last_seen_at: '2026-12-15T21:00:00Z' }],
  }));
  assert.equal(future.seats.silentDated, 1);
  assert.equal(future.seats.oldestSilentAgeS, 0);
  assert.equal(future.seats.oldestSilentAge, 'now');
});

test('undated items are counted, never aged 0', () => {
  const s = synth({
    units: [
      { id: 'u1', region: 'R4', kind: 'free_seat', alive: 'waiting' },
      { id: 'u2', region: 'R4', kind: 'paid_seat', alive: 'stopped', last_seen_at: '2026-12-15T15:00:00Z' },
      { id: 'u3', region: 'R4', kind: 'phone_seat', alive: 'waiting' },
    ],
    quests: [
      { id: 'qa', region: 'R8', title: 'a', status: 'todo', lane: 'free', assignee: '', difficulty: 1, age_h: null },
      { id: 'qb', region: 'R8', title: 'b', status: 'todo', lane: 'free', assignee: '', difficulty: 1, age_h: -5 },
      { id: 'qc', region: 'R8', title: 'c', status: 'claimed', lane: 'free', assignee: '', difficulty: 1, age_h: 2 },
    ],
    meters: [
      { id: 'ma', region: 'R1', value: 1, level: 'AMBER', target: 't', why: 'w' },
      { id: 'mb', region: 'R1', value: 1, level: 'RED', target: 't', why: 'w', seen_at: '2026-12-15T18:00:00Z' },
    ],
    machines: [{ id: 'mx', region: 'R7', kind: 'server', state: 'ok', cpu_pct: 10, gpu_pct: null, ram_free_gb: null, ram_total_gb: null }],
  });
  const r = summaryData(s);
  // Silent seats: 2 undated + 1 dated 5 h ago. Oldest is the dated one —
  // an undated seat aged 0 would still lose here, so also check the count
  // and the all-undated case below, where aged-0 would read 'now'.
  assert.equal(r.seats.silent, 3);
  assert.equal(r.seats.silentUndated, 2);
  assert.equal(r.seats.silentDated, 1);
  assert.equal(r.seats.oldestSilentAgeS, 5 * 3600);
  // Quests: null age_h and negative age_h are both undated.
  assert.equal(r.quests.dated, 1);
  assert.equal(r.quests.undated, 2);
  assert.equal(r.quests.oldestAgeS, 2 * 3600);
  // Fires: the stopped seat is dated 5 h, the RED meter 2 h, AMBER undated.
  assert.equal(r.fires.open, 3);
  assert.equal(r.fires.dated, 2);
  assert.equal(r.fires.undated, 1);
  assert.equal(r.fires.oldestAgeS, 5 * 3600);
  assert.equal(r.fires.worstSize, sizeOf('RED', 2 * 3600), 'worst dated size: 2 h at RED base 4 (size 12) beats 5 h at AMBER base 1 (size 6), while the oldest fire is the AMBER one');

  const allUndated = summaryData(synth({
    units: [{ id: 'u1', region: 'R4', kind: 'free_seat', alive: 'waiting' }],
    meters: [], machines: [], quests: [],
  }));
  assert.equal(allUndated.seats.silentUndated, 1);
  assert.equal(allUndated.seats.oldestSilentAgeS, null);
  assert.equal(allUndated.seats.oldestSilentAge, '?', 'undated is ?, never aged 0 / now');
  assert.ok(allUndated.line.includes('silent=?'));
});

// ---- shape, refusals, purity -------------------------------------------------

test('done and void quests are not open and never win the oldest age', () => {
  const s = synth({
    quests: [
      { id: 'qd', region: 'R8', title: 'done', status: 'done', lane: 'x', assignee: '', difficulty: 1, age_h: 9000 },
      { id: 'qv', region: 'R8', title: 'void', status: 'void', lane: 'x', assignee: '', difficulty: 1, age_h: 8000 },
      { id: 'qt', region: 'R8', title: 'todo', status: 'todo', lane: 'x', assignee: '', difficulty: 1, age_h: 1 },
    ],
  });
  const r = summaryData(s);
  assert.equal(r.quests.open, 1);
  assert.deepEqual(r.quests.byStage, { todo: 1, claimed: 0, blocked: 0 });
  assert.equal(r.quests.oldestAgeS, 3600);
});

test('worst slot is the worst level present even when a dated size crosses over', () => {
  // DECIDED: `worst` reports the worst size CLASS present (RED base 4 beats
  // AMBER base 1); `worstSize` is the largest dated sizeOf, which a long
  // AMBER can win (100 h -> size 101 vs a fresh RED -> 8). Both are pinned.
  const s = synth({
    units: [], quests: [], machines: [],
    meters: [
      { id: 'fresh_red', region: 'R1', value: 1, level: 'RED', target: 't', why: 'w', seen_at: '2026-12-15T19:00:00Z' },
      { id: 'old_amber', region: 'R1', value: 1, level: 'AMBER', target: 't', why: 'w', seen_at: '2026-12-11T16:00:00Z' },
    ],
  });
  const r = summaryData(s);
  assert.equal(r.fires.worstLevel, 'RED');
  assert.equal(r.fires.worstSize, sizeOf('AMBER', 100 * 3600));
  assert.equal(r.fires.oldestAgeS, 100 * 3600);
  assert.ok(r.line.includes('worst=RED'));
});

test('worst size class follows the fires base sizes when no RED fire burns', () => {
  const s = synth({
    units: [], quests: [], machines: [],
    meters: [{ id: 'ma', region: 'R1', value: 1, level: 'AMBER', target: 't', why: 'w', seen_at: '2026-12-15T19:00:00Z' }],
  });
  const r = summaryData(s);
  assert.equal(r.fires.worstLevel, 'AMBER');
  assert.equal(r.fires.worstSize, sizeOf('AMBER', 3600));
  assert.ok(r.line.includes('worst=AMBER'));
});

test('worst slot keeps the size class, not the dated size, on a complete snapshot with dated fires', () => {
  // PHONE REVIEW (row t_261216080224503413): a phone seat read the line and
  // expected the worst slot to print `fires.worstSize` via sizeOf (the old
  // AMBER's 101) instead of `fires.worstLevel`. Reproduced first (RED on the
  // shipped line — it renders worst=RED, never worst=101), then adjudicated:
  // DECIDED (README, worst size class) the slot is the worst size CLASS
  // present — the largest base among open fires, so a present RED beats a
  // bigger-dated AMBER — while `worstSize` is the breakdown-only field,
  // because a long-burning AMBER out-sizes a fresh RED and that size must
  // never masquerade as the world's worst. This test pins why the line is
  // right: the class in the line, the size in the breakdown, nothing lost.
  const s = synth({
    units: [{ id: 's_work', region: 'R4', kind: 'free_seat', alive: 'working', last_seen_at: '2026-12-15T19:00:00Z' }],
    quests: [{ id: 'q_todo', region: 'R8', title: 'todo', status: 'todo', lane: 'free', assignee: '', difficulty: 2, age_h: 5 }],
    machines: [{ id: 'mach1', region: 'R7', kind: 'server', state: 'ok', cpu_pct: 50, gpu_pct: 50, ram_free_gb: 5, ram_total_gb: 10 }],
    meters: [
      { id: 'm_red_fresh', region: 'R1', value: 1, level: 'RED', target: 't', why: 'w', seen_at: '2026-12-15T19:00:00Z' },
      { id: 'm_amber_old', region: 'R1', value: 1, level: 'AMBER', target: 't', why: 'w', seen_at: '2026-12-11T16:00:00Z' },
    ],
  });
  const r = summaryData(s);
  assert.equal(r.fires.complete, true);
  assert.equal(r.fires.dated, 2);
  // The dated size belongs to the 100 h AMBER and stays in the breakdown.
  assert.equal(r.fires.worstSize, sizeOf('AMBER', 100 * 3600), 'the dated size is the old AMBER: 101, not the fresh RED 8');
  assert.equal(r.fires.worstLevel, 'RED', 'the worst size CLASS present is RED: base 4 beats the AMBER base 1');
  // The line carries the class; the sizeOf number never enters it.
  assert.equal(r.line, 'seats working=1 alive=1 total=1 | quests todo=1 claimed=0 blocked=0 | fires open=2 RED=1 AMBER=1 worst=RED | silent=none | qold=5h | fold=4d | machines loaded=50% | gaps=0');
  assert.ok(!r.line.includes('worst=101'), 'the raw sizeOf number never enters the line');
  assert.ok(LINE_RE.test(r.line));
});

test('a missing or non-object snapshot is refused, never summarised', () => {
  for (const bad of [null, undefined, 42, 'snap', []]) {
    assert.throws(() => summaryData(bad), TypeError);
    assert.throws(() => renderSummary(bad), TypeError);
  }
});

test('an unparseable pinned read time is the at gap, counts intact', () => {
  const r = summaryData(synth(), { at: 'not-a-time' });
  assert.equal(r.at, null);
  assert.deepEqual(r.gaps, [{ section: 'at' }]);
  assert.ok(r.line.includes('silent=?') && r.line.includes('gaps=1'));
  assert.equal(r.seats.working, 1);
});

test('malformed entries never crash the summary', () => {
  const s = synth({
    units: [null, 42, { id: 'ok', region: 'R4', kind: 'free_seat', alive: 'working' }, { id: 'odd', region: 'R4', kind: 'free_seat', alive: 'paused' }],
    meters: [null, { id: 'm', region: 'R1', value: 1, level: 'RED', target: 't', why: 'w' }],
    machines: [null, { id: 'mach', region: 'R7', kind: 'server', state: 'ok', cpu_pct: 20, gpu_pct: null, ram_free_gb: null, ram_total_gb: null }],
    quests: [null, { id: 'q', region: 'R8', title: 't', status: 'todo', lane: 'x', assignee: '', difficulty: 1, age_h: 1 }],
  });
  const r = summaryData(s);
  assert.equal(r.seats.total, 2);
  assert.equal(r.seats.working, 1);
  assert.equal(r.seats.silent, 0, 'an out-of-enum alive value is neither working nor silent (waiting/stopped)');
  assert.equal(r.units.total, 4, 'collection totals count every entry, malformed included');
  assert.equal(r.fires.open, 1, 'only the object RED meter derives a fire');
  assert.equal(r.quests.open, 1);
  assert.equal(r.machines.reporting, 1);
  assert.ok(LINE_RE.test(r.line));
});

test('pinned forms, numeric record timestamps and unknown quest statuses', () => {
  assert.ok(Object.isFrozen(SEAT_KINDS));
  const s = synth({
    units: [{ id: 'sn', region: 'R4', kind: 'paid_seat', alive: 'waiting', last_seen_at: Date.parse('2026-12-15T17:00:00Z') }],
    quests: [
      { id: 'q?', region: 'R8', title: 'odd', status: 'paused', lane: 'x', assignee: '', difficulty: 1, age_h: 99 },
      { id: 'qt', region: 'R8', title: 'todo', status: 'todo', lane: 'x', assignee: '', difficulty: 1, age_h: 1 },
    ],
  });
  const r = summaryData(s);
  assert.equal(r.seats.oldestSilentAgeS, 3 * 3600, 'a numeric epoch-ms record timestamp ages like an ISO one');
  assert.equal(r.quests.total, 2);
  assert.equal(r.quests.open, 1, 'an out-of-enum status is not an open stage');
  assert.equal(r.quests.oldestAgeS, 3600);
  assert.equal(renderSummary(s, { at: '2026-12-15T22:00:00Z' }), summaryData(s, { at: '2026-12-15T22:00:00Z' }).line);
  assert.equal(renderSummary(s, { at: '2026-12-15T22:00:00Z' }).includes('silent=5h'), true);
});

test('summaryData never mutates its input', () => {
  const s = synth();
  const before = structuredClone(s);
  summaryData(s);
  summaryData(s, { at: '2026-12-15T22:00:00Z' });
  assert.deepEqual(s, before);
  const real = structuredClone(snap);
  const realBefore = structuredClone(real);
  summaryData(real);
  assert.deepEqual(real, realBefore);
});
