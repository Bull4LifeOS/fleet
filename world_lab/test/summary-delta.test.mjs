// Tests for piece summary-delta (world_lab/pieces/summary-delta/summary-delta.mjs): the delta line for two
// world-summary reads — same bounded template family as the landed world-summary (G-32) piece, every slot a
// signed change (after − before), a gap on either side rendered as the gap marker and counted, never an invented
// zero. delta(x,x) is all-zero where the two reads resolve, delta(b,a) is the slot-for-slot negation of
// delta(a,b), every number in the line reconciles with the two reads, and the line length is bounded by the
// stated template. Pinned to the real snapshot (data/snapshot/world.json, cut 2026-12-15) plus planted
// synthetic pairs; the reads are never mutated.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { summaryData } from '../pieces/world-summary/world-summary.mjs';
import {
  TEMPLATE, SLOTS, GAP, MAX_LINE_CHARS,
  summaryDelta, renderSummaryDelta, readSummaryDelta,
} from '../pieces/summary-delta/summary-delta.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));
const modSrc = readFileSync(new URL('../pieces/summary-delta/summary-delta.mjs', import.meta.url), 'utf8');
const summarySrc = readFileSync(new URL('../pieces/world-summary/world-summary.mjs', import.meta.url), 'utf8');

// One pinned read time for every fixture: no wall clock is ever read.
const PIN = '2026-12-15T20:00:00Z';

function unit(id, over = {}) {
  return { id, region: 'R4', kind: 'paid_seat', alive: 'working', last_seen_at: '2026-12-15T19:00:00Z', ...over };
}
function meter(id, level, over = {}) {
  return { id, region: 'R1', level, value: 50, seen_at: '2026-12-15T19:00:00Z', why: 'planted', ...over };
}
function machine(id, over = {}) {
  return { id, region: 'R7', kind: 'box', state: 'GREEN', cpu_pct: 50, ...over };
}
function quest(id, status, over = {}) {
  return { id, region: 'R8', status, created_at: '2026-12-15T10:00:00Z', title: 'planted', ...over };
}

// The base fixture: every slot resolves at PIN, so the identity delta is all-zero.
// seats: total 3, working 1, alive 2, silent 2 (oldest born 17:00 -> 3h at PIN)
// quests: total 4, open 3, todo 1 / claimed 1 / blocked 1, oldest born 10:00 -> 10h
// fires: 4 open (m_red RED 19:00, m_amber AMBER 19:30, s_stop stopped 18:00, q_blocked 19:00),
//        RED 1, AMBER 3, worst RED, oldest born 18:00 -> 2h
// machines: 3 total, 2 reporting (50 and 100), mean load 75
function synth(over = {}) {
  return {
    schema: 'b4l-world/1', at: PIN, sources: {},
    units: [
      unit('s_work'),
      unit('s_wait', { kind: 'free_seat', alive: 'waiting', last_seen_at: '2026-12-15T17:00:00Z' }),
      unit('s_stop', { kind: 'phone_seat', alive: 'stopped', last_seen_at: '2026-12-15T18:00:00Z' }),
      unit('lead1', { kind: 'lead' }),
      unit('run1', { kind: 'runner' }),
    ],
    meters: [meter('m_red', 'RED'), meter('m_amber', 'AMBER', { seen_at: '2026-12-15T19:30:00Z' })],
    machines: [machine('mach1'), machine('mach2', { cpu_pct: 100 }), machine('mach3', { state: undefined, cpu_pct: null })],
    quests: [
      quest('q_todo', 'todo'),
      quest('q_claimed', 'claimed', { created_at: '2026-12-15T14:00:00Z' }),
      quest('q_blocked', 'blocked', { created_at: '2026-12-15T19:00:00Z' }),
      quest('q_done', 'done'),
    ],
    jobs: [],
    ...over,
  };
}
const undatedSilent = (over = {}) => synth({
  units: [
    unit('s_work'),
    unit('s_wait', { kind: 'free_seat', alive: 'waiting', last_seen_at: undefined }),
    unit('s_stop', { kind: 'phone_seat', alive: 'stopped', last_seen_at: undefined }),
    unit('lead1', { kind: 'lead' }),
  ],
  ...over,
});
const many = (n, over = {}) => Array.from({ length: n }, (_, i) => unit(`s${i}`, over));

// The planted "after" snapshot, with the hand-computed expectation of every delta slot:
// s_work working->waiting, m_red RED->GREEN, q_todo todo->blocked, mach2 100->40,
// s_wait 17:00->19:30 (oldest silent becomes s_stop 18:00), q_todo born 10:00->09:00,
// m_amber seen 19:30->15:00. q_todo is blocked now, so it is an open fire at 09:00 (11h) and
// is the oldest open fire (beating m_amber 5h and s_stop 2h): fold delta = 11h - 2h = 9h.
function after(over = {}) {
  return { ...synth(), ...over,
    units: synth().units
      .map((u) => (u.id === 's_work' ? { ...u, alive: 'waiting' } : u))
      .map((u) => (u.id === 's_wait' ? { ...u, last_seen_at: '2026-12-15T19:30:00Z' } : u)),
    meters: synth().meters
      .map((m) => (m.id === 'm_red' ? { ...m, level: 'GREEN' } : m))
      .map((m) => (m.id === 'm_amber' ? { ...m, seen_at: '2026-12-15T15:00:00Z' } : m)),
    quests: synth().quests
      .map((q) => (q.id === 'q_todo' ? { ...q, status: 'blocked', created_at: '2026-12-15T09:00:00Z' } : q)),
    machines: synth().machines.map((m) => (m.id === 'mach2' ? { ...m, cpu_pct: 40 } : m)),
  };
}

const BASE_LINE = 'seats working=1 alive=2 total=3 | quests todo=1 claimed=1 blocked=1 | fires open=4 RED=1 AMBER=3 worst=RED | silent=3h | qold=10h | fold=2h | machines loaded=75% | gaps=0';
// The hand-computed delta line of (synth(), after()): after − before, slot for slot.
const EXPECTED_DELTA_LINE = 'seats working=-1 alive=0 total=0 | quests todo=-1 claimed=0 blocked=+1 | fires open=0 RED=-1 AMBER=+1 worst=RED>AMBER | silent=-3600 | qold=+3600 | fold=+32400 | machines loaded=-30 | gaps=0';

const parseLine = (line) => {
  const m = /^seats working=(\S+) alive=(\S+) total=(\S+) \| quests todo=(\S+) claimed=(\S+) blocked=(\S+) \| fires open=(\S+) RED=(\S+) AMBER=(\S+) worst=(\S+) \| silent=(\S+) \| qold=(\S+) \| fold=(\S+) \| machines loaded=(\S+) \| gaps=(\d+)$/.exec(line);
  if (!m) throw new Error(`line does not parse: ${line}`);
  return Object.fromEntries(SLOTS.map((s, i) => [s, m[i + 1]]));
};
/** The exact negation of one rendered token: numbers negate, a transition mirrors, a word is symmetric. */
const negateToken = (t) => {
  if (t === '?' || t === '0') return t;
  if (t.startsWith('+')) return `-${t.slice(1)}`;
  if (t.startsWith('-')) return `+${t.slice(1)}`;
  if (t.includes('>')) { const [x, y] = t.split('>'); return `${y}>${x}`; }
  return t;
};
const num = (v) => (typeof v === 'number' && Number.isFinite(v) ? v : null);
const trimN = (x, places) => {
  const p = 10 ** places;
  const r = Math.round(x * p) / p;
  return Number.isInteger(r) ? String(r) : r.toFixed(places).replace(/0+$/, '').replace(/\.$/, '');
};
const deltaToken = (b, a, places) => (a - b === 0 ? '0' : `${a - b < 0 ? '-' : '+'}${trimN(Math.abs(a - b), places)}`);

/** Every number of a rendered line, recomputed straight from the two reads (DONE-WHEN 3). */
function reconcileLine(line, before, after, gapCount) {
  const tokens = parseLine(line);
  const want = (slot, value) => assert.equal(tokens[slot], value, `${slot}: ${tokens[slot]} != ${value}`);
  const count = (slot, pick) => {
    const b = num(pick(before));
    const a = num(pick(after));
    if (b === null || a === null) want(slot, GAP);
    else want(slot, deltaToken(b, a, 0));
  };
  count('working', (r) => r.seats.working);
  count('alive', (r) => r.seats.alive);
  count('total', (r) => r.seats.total);
  count('todo', (r) => r.quests.byStage.todo);
  count('claimed', (r) => r.quests.byStage.claimed);
  count('blocked', (r) => r.quests.byStage.blocked);
  count('open', (r) => r.fires.open);
  count('RED', (r) => r.fires.byLevel.RED);
  count('AMBER', (r) => r.fires.byLevel.AMBER);
  // the worst class: the unchanged word, the moved transition, or the gap marker
  const resolveWorst = (r) => {
    if (r.fires?.complete !== true) return null;
    const w = r.fires.worstLevel;
    if (w === undefined) return null;
    return w === null ? 'none' : (['RED', 'AMBER', 'none'].includes(w) ? w : null);
  };
  const wb = resolveWorst(before);
  const wa = resolveWorst(after);
  if (wb === null || wa === null) want('worst', GAP);
  else want('worst', wb === wa ? wb : `${wb}>${wa}`);
  // the three age slots: signed seconds, '0' when both sides agree, the transition
  // when one side has no oldest age, '?' when either side cannot resolve one
  const age = (slot, pick) => {
    const st = (r) => {
      const p = pick(r);
      const c = num(p.count);
      if (c === null) return 'gap';
      if (c === 0) return 'none';
      const s = num(p.ageS);
      return s === null ? 'gap' : { s };
    };
    const b = st(before);
    const a = st(after);
    if (b === 'gap' || a === 'gap') want(slot, GAP);
    else if (b === 'none' && a === 'none') want(slot, '0');
    else if (b === 'none' || a === 'none') want(slot, `${pick(before).word}>${pick(after).word}`);
    else want(slot, deltaToken(b.s, a.s, 3));
  };
  age('silent', (r) => ({ count: r.seats.silent, ageS: r.seats.oldestSilentAgeS, word: r.seats.oldestSilentAge }));
  age('qold', (r) => ({ count: r.quests.open, ageS: r.quests.oldestAgeS, word: r.quests.oldestAge }));
  age('fold', (r) => ({ count: r.fires.open, ageS: r.fires.oldestAgeS, word: r.fires.oldestAge }));
  const lb = num(before.machines.loadPct);
  const la = num(after.machines.loadPct);
  if (lb === null || la === null) want('loaded', GAP);
  else want('loaded', deltaToken(lb, la, 1));
  if (gapCount !== undefined) assert.equal(tokens.gaps, String(gapCount), 'the gaps token is the report\'s own count');
}

// ---------- 1. the template (DONE-WHEN 4: exactly the stated slots) ----------

test('the delta template names every slot and nothing else', () => {
  assert.equal(TEMPLATE, 'seats working={working} alive={alive} total={total} | quests todo={todo} claimed={claimed} blocked={blocked} | fires open={open} RED={RED} AMBER={AMBER} worst={worst} | silent={silent} | qold={qold} | fold={fold} | machines loaded={loaded} | gaps={gaps}');
  assert.ok(Object.isFrozen(SLOTS));
  assert.deepEqual(SLOTS, ['working', 'alive', 'total', 'todo', 'claimed', 'blocked', 'open', 'RED', 'AMBER', 'worst', 'silent', 'qold', 'fold', 'loaded', 'gaps']);
  assert.equal(GAP, '?');
  // the same labels and the same order as the landed world-summary line template
  assert.ok(summarySrc.includes(TEMPLATE), 'the delta template must be world-summary\'s line template');
  // the bound is the template's fixed text plus the widest token each slot can render
  const fixed = TEMPLATE.length - SLOTS.reduce((n, s) => n + `{${s}}`.length, 0);
  const widths = { working: 8, alive: 8, total: 8, todo: 8, claimed: 8, blocked: 8, open: 8, RED: 8, AMBER: 8, worst: 9, silent: 13, qold: 13, fold: 13, loaded: 6, gaps: 2 };
  assert.equal(MAX_LINE_CHARS, fixed + SLOTS.reduce((n, s) => n + widths[s], 0));
});

// ---------- 2. the identity law (DONE-WHEN 1) ----------

test('identity delta is all zero on dated planted reads', () => {
  const read = summaryData(synth());
  assert.equal(read.line, BASE_LINE, 'the base fixture read resolves every slot');
  const d = summaryDelta(read, read);
  assert.equal(d.line, 'seats working=0 alive=0 total=0 | quests todo=0 claimed=0 blocked=0 | fires open=0 RED=0 AMBER=0 worst=RED | silent=0 | qold=0 | fold=0 | machines loaded=0 | gaps=0');
  assert.equal(d.changed, 0, 'nothing moved between a read and itself');
  assert.equal(d.gapCount, 0);
  assert.deepEqual(d.gaps, []);
  for (const s of SLOTS) {
    assert.equal(d.slots[s].gap, false, `${s} must not be a gap on identity`);
    if (s === 'gaps' || s === 'worst') continue;
    assert.equal(d.slots[s].text, '0', `${s}: ${d.slots[s].text}`);
    assert.equal(d.slots[s].delta, 0, `${s} delta`);
  }
  // the same read at any pinned form gives the same identity line
  assert.equal(renderSummaryDelta(summaryData(synth(), { at: PIN }), summaryData(synth())), d.line);
});

test('identity delta on the real snapshot keeps the two markers and zeroes the rest', () => {
  const read = summaryData(snap);
  assert.equal(read.line, 'seats working=15 alive=20 total=24 | quests todo=67 claimed=33 blocked=0 | fires open=24 RED=3 AMBER=21 worst=RED | silent=? | qold=12d | fold=? | machines loaded=54.5% | gaps=0');
  const d = summaryDelta(read, read);
  // the cut's 9 silent seats and 24 fires are undated: those two slots keep their marker
  assert.equal(d.line, 'seats working=0 alive=0 total=0 | quests todo=0 claimed=0 blocked=0 | fires open=0 RED=0 AMBER=0 worst=RED | silent=? | qold=0 | fold=? | machines loaded=0 | gaps=2');
  assert.equal(d.gapCount, 2);
  assert.deepEqual(d.gaps, [{ slot: 'silent', side: 'both' }, { slot: 'fold', side: 'both' }]);
  assert.equal(d.changed, 0, 'a marker is unknown, not a change');
});

// ---------- 3. the negation law (DONE-WHEN 1: swap) ----------

test('swapping the two reads negates every slot exactly', () => {
  const pairs = [
    [summaryData(synth()), summaryData(after())],
    [summaryData(after()), summaryData(synth())],
    [summaryData(snap), summaryData(synth())],
    [summaryData(synth({ units: undefined })), summaryData(synth())],
    [summaryData(synth()), summaryData(synth({ machines: undefined }))],
    [summaryData(synth()), summaryData(synth({ quests: 'nope' }))],
    [summaryData(synth()), summaryData(synth(), { at: 'not-a-time' })],
    [summaryData(synth()), summaryData(undatedSilent())],
    [summaryData(undatedSilent({ units: [unit('s_work')] })), summaryData(synth())],
  ];
  for (const [a, b] of pairs) {
    const f = summaryDelta(a, b);
    const r = summaryDelta(b, a);
    assert.equal(r.gapCount, f.gapCount, 'gap count is symmetric under the swap');
    assert.equal(r.changed, f.changed, 'changed count is symmetric under the swap');
    for (const s of SLOTS) {
      assert.equal(r.slots[s].gap, f.slots[s].gap, `${s}: gap flag must not flip`);
      assert.equal(r.slots[s].text, negateToken(f.slots[s].text), `${s}: ${r.slots[s].text} != -${f.slots[s].text}`);
      if (f.slots[s].delta === null) assert.equal(r.slots[s].delta, null, `${s}: null delta stays null`);
      else assert.equal(r.slots[s].delta, f.slots[s].delta === 0 ? 0 : -f.slots[s].delta, `${s}: signed delta must negate`);
    }
    assert.equal(renderSummaryDelta(b, a), r.line);
  }
});

// ---------- 4. reconciliation (DONE-WHEN 3) ----------

test('every number of the delta line reconciles with the two input summaries', () => {
  const pairs = [
    [summaryData(synth()), summaryData(after())],
    [summaryData(after()), summaryData(synth())],
    [summaryData(synth()), summaryData(synth())],
    [summaryData(snap), summaryData(synth())],
    [summaryData(synth()), summaryData(synth({ machines: undefined }))],
    [summaryData(synth({ meters: [] })), summaryData(synth({ meters: [meter('m_red', 'RED')] }))],
    [summaryData(synth()), summaryData(synth(), { at: 'not-a-time' })],
    [summaryData(synth({ quests: [quest('q_only', 'todo')] })), summaryData(synth({ quests: [quest('q_only', 'blocked')] }))],
    [summaryData(synth()), summaryData(undatedSilent({ units: [unit('s_work')] }))],
  ];
  for (const [a, b] of pairs) {
    const d = summaryDelta(a, b);
    reconcileLine(d.line, a, b, d.gapCount);
    for (const s of SLOTS) {
      assert.equal(d.slots[s].slot, s);
      assert.equal(d.slots[s].gap, d.gaps.some((g) => g.slot === s), `${s}: gap flag matches the gap list`);
      if (!d.slots[s].gap && d.slots[s].kind !== 'word' && d.slots[s].kind !== 'gaps') {
        if (d.slots[s].kind === 'age' && d.slots[s].text.includes('>')) {
          assert.equal(d.slots[s].delta, null, `${s}: an age transition has no numeric delta`);
        } else {
          assert.ok(Number.isFinite(d.slots[s].delta), `${s}: delta is a finite number`);
        }
      }
    }
    assert.equal(d.gapCount, d.gaps.length);
    // changed counts exactly the slots that moved (a gap is unknown, not a change;
    // the gaps slot is the delta's own gap count, never a moved slot)
    const moved = SLOTS.filter((s) => s !== 'gaps' && !d.gaps.some((g) => g.slot === s) && d.slots[s].text !== '0'
      && d.slots[s].text !== 'RED' && d.slots[s].text !== 'AMBER' && d.slots[s].text !== 'none').length;
    assert.equal(d.changed, moved, `changed ${d.changed} != ${moved}`);
  }
});

// ---------- 5. the planted delta, slot by slot (DONE-WHEN 1 and 3) ----------

test('the planted pair renders every signed slot exactly', () => {
  const d = summaryDelta(summaryData(synth()), summaryData(after()));
  assert.equal(d.line, EXPECTED_DELTA_LINE);
  assert.equal(d.at.before, '2026-12-15T20:00:00.000Z');
  assert.equal(d.at.after, '2026-12-15T20:00:00.000Z');
  assert.equal(d.at.same, true);
  assert.equal(d.slots.working.delta, -1);
  assert.equal(d.slots.alive.delta, 0);
  assert.equal(d.slots.total.delta, 0);
  assert.equal(d.slots.todo.delta, -1);
  assert.equal(d.slots.claimed.delta, 0);
  assert.equal(d.slots.blocked.delta, 1);
  assert.equal(d.slots.open.delta, 0);
  assert.equal(d.slots.RED.delta, -1);
  assert.equal(d.slots.AMBER.delta, 1);
  assert.equal(d.slots.worst.before, 'RED');
  assert.equal(d.slots.worst.after, 'AMBER');
  assert.equal(d.slots.worst.delta, null, 'a class is not a number');
  assert.equal(d.slots.silent.delta, -3600);
  assert.equal(d.slots.qold.delta, 3600);
  assert.equal(d.slots.fold.delta, 32400);
  assert.equal(d.slots.loaded.delta, -30);
  assert.equal(d.slots.gaps.text, '0');
  assert.equal(d.gapCount, 0);
  assert.deepEqual(d.gaps, []);
  assert.equal(d.inputGaps.before, 0);
  assert.equal(d.inputGaps.after, 0);
  assert.equal(d.changed, 10, 'working, todo, blocked, RED, AMBER, worst, silent, qold, fold, loaded');
  assert.equal(renderSummaryDelta(summaryData(synth()), summaryData(after())), EXPECTED_DELTA_LINE);
});

// ---------- 6. gaps on either side (DONE-WHEN 2) ----------

test('a gap slot on the before side renders the marker and counts one gap', () => {
  const read = summaryData(synth());
  // every silent seat on the before side is undated: the oldest silent age cannot resolve there
  const d = summaryDelta(summaryData(undatedSilent()), read);
  assert.equal(d.slots.silent.text, GAP);
  assert.equal(d.slots.silent.gap, true);
  assert.deepEqual(d.gaps, [{ slot: 'silent', side: 'before' }]);
  assert.equal(d.gapCount, 1);
  // the other slots still delta exactly
  assert.equal(d.slots.working.text, '0');
  assert.equal(d.slots.qold.text, '0');
  // the before read's stopped seat is undated so it opens no dated fire at 18:00; the after
  // read dates that fire, moving the oldest fire from 1h (m_red/q_blocked) to 2h (s_stop)
  assert.equal(d.slots.fold.text, '+3600');
  assert.equal(d.slots.loaded.text, '0');
  reconcileLine(d.line, summaryData(undatedSilent()), read, 1);
});

test('a gap slot on the after side renders the marker and counts one gap', () => {
  const read = summaryData(synth());
  // no machine reports a load on the after side: the loaded slot is a gap, never 0
  const noLoad = summaryData(synth({ machines: [machine('mach1', { cpu_pct: null }), machine('mach2', { cpu_pct: null })] }));
  const d = summaryDelta(read, noLoad);
  assert.equal(d.slots.loaded.text, GAP);
  assert.deepEqual(d.gaps, [{ slot: 'loaded', side: 'after' }]);
  assert.equal(d.gapCount, 1);
  assert.equal(d.slots.working.text, '0');
  assert.equal(d.slots.qold.text, '0');
  assert.equal(d.slots.open.text, '0');
  // and the mirror image gaps on the before side instead
  const mirror = summaryDelta(noLoad, read);
  assert.equal(mirror.slots.loaded.text, GAP);
  assert.deepEqual(mirror.gaps, [{ slot: 'loaded', side: 'before' }]);
});

test('an unresolvable pin on one side gaps the three age slots only', () => {
  const read = summaryData(synth());
  const unpinned = summaryData(synth(), { at: 'not-a-time' });
  const d = summaryDelta(read, unpinned);
  assert.equal(d.slots.silent.text, GAP);
  assert.equal(d.slots.qold.text, GAP);
  assert.equal(d.slots.fold.text, GAP);
  assert.equal(d.gapCount, 3);
  assert.deepEqual(d.gaps, [{ slot: 'silent', side: 'after' }, { slot: 'qold', side: 'after' }, { slot: 'fold', side: 'after' }]);
  // counts survive an unresolvable pin and still delta exactly
  assert.equal(d.slots.working.text, '0');
  assert.equal(d.slots.open.text, '0');
  assert.equal(d.slots.loaded.text, '0');
  assert.equal(d.at.after, null);
  assert.equal(d.at.same, false);
});

test('both sides missing a slot renders the marker once with side both', () => {
  const a = summaryData(undatedSilent());
  const b = summaryData(undatedSilent({ meters: [meter('m_amber', 'GREEN')] }));
  const d = summaryDelta(a, b);
  // each side has two silent seats and neither is dated, so no oldest silent age resolves on either side
  assert.equal(d.slots.silent.text, GAP);
  assert.deepEqual(d.gaps, [{ slot: 'silent', side: 'both' }]);
  assert.equal(d.gapCount, 1);
  assert.equal(d.slots.qold.text, '0');
  reconcileLine(d.line, a, b, 1);
});

test('one absent collection gaps the seats, the fires and the ages it owns together', () => {
  const read = summaryData(synth());
  const noUnits = summaryData(synth({ units: undefined }));
  assert.equal(noUnits.gapCount, 1, 'the read itself counts the missing collection');
  const d = summaryDelta(read, noUnits);
  for (const s of ['working', 'alive', 'total', 'silent', 'open', 'RED', 'AMBER', 'worst', 'fold']) {
    assert.equal(d.slots[s].text, GAP, `${s} must be a gap when the units collection is absent`);
    assert.equal(d.slots[s].gap, true, `${s} gap flag`);
  }
  assert.equal(d.gapCount, 9);
  assert.deepEqual(d.gaps[0], { slot: 'working', side: 'after' });
  // the sections the after read still holds delta exactly
  assert.equal(d.slots.todo.text, '0');
  assert.equal(d.slots.qold.text, '0');
  assert.equal(d.slots.loaded.text, '0');
  reconcileLine(d.line, read, noUnits, 9);
});

// ---------- 7. the worst class slot ----------

test('the worst class slot keeps the unchanged word and renders the transition on a move', () => {
  const read = summaryData(synth());
  assert.equal(summaryDelta(read, summaryData(synth())).slots.worst.text, 'RED');
  // RED -> AMBER when the RED meter turns GREEN
  const amber = summaryData(synth({ meters: [meter('m_amber', 'AMBER', { seen_at: '2026-12-15T19:30:00Z' })] }));
  assert.equal(summaryDelta(read, amber).slots.worst.text, 'RED>AMBER');
  // AMBER -> none when the last fire clears
  const clear = summaryData(synth({ meters: [meter('m_amber', 'GREEN')], units: [unit('s_work')], quests: [quest('q_only', 'todo')] }));
  assert.equal(summaryDelta(amber, clear).slots.worst.text, 'AMBER>none');
  assert.equal(summaryDelta(clear, clear).slots.worst.text, 'none');
  // no fires at all reads none on both sides and never a gap
  assert.equal(summaryDelta(clear, clear).gapCount, 0);
  // an incomplete fire set on one side is a gap, never a class
  const partial = summaryData(synth({ meters: undefined }));
  const gapWorst = summaryDelta(read, partial);
  assert.equal(gapWorst.slots.worst.text, GAP);
  assert.deepEqual(gapWorst.gaps.find((g) => g.slot === 'worst'), { slot: 'worst', side: 'after' });
});

// ---------- 7b. worst does not fabricate 'none' for a complete fires section with no worstLevel ----------
test('a complete fires section carrying no worstLevel at all is a gap, never worst=none', () => {
  const read = summaryData(synth());
  // fabricate a read whose fires are marked complete but carry no worstLevel field
  const noClass = structuredClone(read);
  delete noClass.fires.worstLevel;
  noClass.fires.complete = true;
  const d = summaryDelta(read, noClass);
  assert.equal(d.slots.worst.text, GAP, 'absent worstLevel must not render as none');
  assert.equal(d.slots.worst.gap, true);
  assert.deepEqual(d.gaps.find((g) => g.slot === 'worst'), { slot: 'worst', side: 'after' });
  // explicit null (zero fires, complete) stays data, not a gap
  const clear = summaryData(synth({ meters: [meter('m_amber', 'GREEN')], units: [unit('s_work')], quests: [quest('q_only', 'todo')] }));
  assert.equal(summaryDelta(clear, clear).slots.worst.text, 'none');
  assert.equal(summaryDelta(clear, clear).gapCount, 0);
  reconcileLine(d.line, read, noClass, d.gapCount);
});

// ---------- 8. the age slots ----------

test('age slots carry signed seconds and the transition when one side has no oldest age', () => {
  const read = summaryData(synth());
  // no silent seat at all on the after side: the absence of an age is not the age 0
  const noSilent = summaryData(synth({ units: [unit('s_work'), unit('lead1', { kind: 'lead' })] }));
  const d = summaryDelta(read, noSilent);
  assert.equal(d.slots.silent.text, '3h>none');
  assert.equal(d.slots.silent.delta, null, 'there is no number to subtract');
  assert.equal(d.slots.silent.gap, false, 'a present empty section is data, not a gap');
  assert.equal(d.gapCount, 0);
  // and the mirror image
  assert.equal(summaryDelta(noSilent, read).slots.silent.text, 'none>3h');
  // both sides without a silent seat: the absence did not change
  assert.equal(summaryDelta(noSilent, noSilent).slots.silent.text, '0');
  assert.equal(summaryDelta(noSilent, noSilent).changed, 0);
  // both sides with undated silent seats: the marker, counted, never an age of 0
  const both = summaryDelta(summaryData(undatedSilent()), summaryData(undatedSilent({ meters: [meter('m_amber', 'GREEN')] })));
  assert.equal(both.slots.silent.text, GAP);
  assert.equal(both.gapCount, 1);
  // a nonzero change below one millisecond renders +0, never rounded up
  // (a fractional age_h keeps the sub-millisecond change; record timestamps round to ms)
  const agedQuest = (ageH) => summaryData(synth({
    quests: [quest('q_only', 'todo', { created_at: undefined, age_h: ageH })],
  }));
  const tiny = summaryDelta(agedQuest(1), agedQuest(1.0000001));
  assert.equal(tiny.slots.qold.text, '+0');
  assert.ok(tiny.slots.qold.delta > 0 && tiny.slots.qold.delta < 0.001, `the exact change stays in the breakdown: ${tiny.slots.qold.delta}`);
  // fractional ages stay exact to the millisecond
  const at = (t) => summaryData(synth({ units: [
    unit('s_wait', { kind: 'free_seat', alive: 'waiting', last_seen_at: t }),
    unit('lead1', { kind: 'lead' }),
  ] }));
  const frac = summaryDelta(at('2026-12-15T17:00:00.000Z'), at('2026-12-15T17:00:00.500Z'));
  assert.equal(frac.slots.silent.text, '-0.5');
  assert.equal(frac.slots.silent.delta, -0.5);
  // a load change that rounds to nothing renders -0 with the exact value kept
  const loadA = summaryData(synth({ machines: [machine('mach1', { cpu_pct: 50.04 })] }));
  const loadB = summaryData(synth({ machines: [machine('mach1', { cpu_pct: 50.00 })] }));
  const ld = summaryDelta(loadA, loadB);
  assert.equal(ld.slots.loaded.text, '-0');
  assert.ok(Math.abs(ld.slots.loaded.delta) > 0 && Math.abs(ld.slots.loaded.delta) < 0.05, `exact load change kept: ${ld.slots.loaded.delta}`);
});

// ---------- 9. bounded length (DONE-WHEN 4) ----------

test('the line length is bounded by the template under planted extremes', () => {
  const extremes = [
    [summaryData(synth()), summaryData(synth({ units: many(100000) }))],
    [summaryData(synth({ units: many(100000) })), summaryData(synth())],
    [summaryData(synth({ quests: many(5000, { kind: 'free_seat' }).map((u, i) => quest(`q${i}`, 'blocked')) })), summaryData(synth())],
    [summaryData(synth()), summaryData(synth({ quests: many(5000, { kind: 'free_seat' }).map((u, i) => quest(`q${i}`, 'todo', { created_at: '2024-12-16T00:00:00Z' })) }))],
    [summaryData(synth({ units: [unit('s_wait', { kind: 'free_seat', alive: 'waiting', last_seen_at: '2024-01-01T00:00:00Z' })] })), summaryData(synth())],
    [summaryData(synth()), summaryData(synth({ machines: [machine('mach1', { cpu_pct: 100 })] }))],
    [summaryData(synth({ machines: [] })), summaryData(synth({ machines: [machine('mach1', { cpu_pct: 0 })] }))],
  ];
  for (const [a, b] of extremes) {
    const d = summaryDelta(a, b);
    assert.ok(d.line.length <= MAX_LINE_CHARS, `line of ${d.line.length} chars exceeds ${MAX_LINE_CHARS}: ${d.line}`);
    assert.ok(!d.line.includes('\n'));
    reconcileLine(d.line, a, b, d.gapCount);
  }
  // every token stays inside its stated vocabulary
  const d = summaryDelta(summaryData(synth()), summaryData(after()));
  const t = parseLine(d.line);
  assert.ok(/^[+-]?\d+$/.test(t.working), t.working);
  assert.ok(/^[+-]?\d+(?:\.\d)?$/.test(t.loaded), t.loaded);
  assert.ok(/^[+-]?\d+(?:\.\d{1,3})?$/.test(t.silent) || /^(?:none|now|\d+(?:s|m|h|d))>(?:none|now|\d+(?:s|m|h|d))$/.test(t.silent), t.silent);
  assert.ok(/^(?:RED|AMBER|none)$/.test(t.worst) || /^(?:RED|AMBER|none)>(?:RED|AMBER|none)$/.test(t.worst), t.worst);
});

test('no record text ever enters the line', () => {
  const hostile = 'x'.repeat(5000);
  const a = summaryData(synth({
    units: [unit(hostile, { alive: 'waiting', why: hostile, row_now: hostile })],
    quests: [quest(hostile, 'todo', { title: hostile, why: hostile })],
    meters: [meter(hostile, 'RED', { why: hostile })],
    machines: [machine(hostile, { why: hostile })],
  }));
  const b = summaryData(synth());
  const line = summaryDelta(a, b).line;
  for (const marker of ['xxx', 'yyy', 'zzz', 'qqq', 'www', '\n']) {
    assert.ok(!line.includes(marker), `the line carries no free text: ${marker}`);
  }
  assert.ok(line.length <= MAX_LINE_CHARS);
  reconcileLine(line, a, b, summaryDelta(a, b).gapCount);
});

// ---------- 10. purity, determinism, refusals ----------

test('the report is pure, deterministic and refuses a non-read input', () => {
  const a = summaryData(synth());
  const b = summaryData(after());
  const aCopy = structuredClone(a);
  const bCopy = structuredClone(b);
  const d1 = summaryDelta(a, b);
  const d2 = summaryDelta(a, b);
  assert.deepEqual(a, aCopy, 'the before read is never mutated');
  assert.deepEqual(b, bCopy, 'the after read is never mutated');
  assert.equal(d1.line, d2.line, 'the same reads render the identical line');
  assert.deepEqual(Object.keys(d1.slots), [...SLOTS], 'the slots map follows the template order');
  for (const bad of [null, undefined, 42, 'read', [], true]) {
    assert.throws(() => summaryDelta(bad, b), TypeError, `before ${String(bad)}`);
    assert.throws(() => summaryDelta(a, bad), TypeError, `after ${String(bad)}`);
  }
  // a truncated read gaps its slots instead of printing NaN
  const partial = { seats: { total: 3 }, quests: {}, fires: {}, machines: {}, sections: { units: true, quests: true, meters: true, machines: true, at: true }, gaps: [], gapCount: 0 };
  const p = summaryDelta(a, partial);
  assert.ok(!p.line.includes('NaN'), `no NaN in the line: ${p.line}`);
  assert.equal(p.slots.working.text, GAP);
  assert.equal(p.slots.qold.text, GAP);
  assert.equal(p.slots.worst.text, GAP);
  assert.equal(p.slots.loaded.text, GAP);
  assert.ok(p.gapCount >= 8, `a truncated read gaps its unresolvable slots: ${p.gapCount}`);
  assert.ok(p.line.length <= MAX_LINE_CHARS);
  // no clock, no randomness, no timers of its own
  for (const banned of ['Math.random', 'Date.now', 'new Date()', 'performance.now', 'setTimeout', 'requestAnimationFrame']) {
    assert.ok(!modSrc.includes(banned), `the module holds no ${banned}`);
  }
});

// ---------- 11. reading two snapshots ----------

test('readSummaryDelta reads two snapshots at one pinned read time', () => {
  const d = readSummaryDelta(synth(), after());
  assert.equal(d.line, EXPECTED_DELTA_LINE);
  assert.equal(d.at.before, d.at.after);
  assert.equal(d.at.same, true);
  assert.equal(d.line, summaryDelta(summaryData(synth()), summaryData(after())).line);
  // an explicit pin applies to both reads
  const pinned = readSummaryDelta(synth(), after(), { at: '2026-12-16T00:00:00Z' });
  assert.equal(pinned.at.before, '2026-12-16T00:00:00.000Z');
  assert.equal(pinned.at.after, '2026-12-16T00:00:00.000Z');
  assert.equal(pinned.slots.silent.delta, -3600, 'the age rule holds at any pin');
  // two different snapshots read at their own times keep both read times
  const own = readSummaryDelta(synth(), after({ at: '2026-12-15T21:00:00Z' }));
  assert.equal(own.at.same, false);
  assert.equal(own.at.after, '2026-12-15T21:00:00.000Z');
  // a missing snapshot is refused by the read, never a guessed zero
  for (const bad of [null, undefined, 'snap', 7]) {
    assert.throws(() => readSummaryDelta(bad, synth()), TypeError);
    assert.throws(() => readSummaryDelta(synth(), bad), TypeError);
  }
});

// ---------- 12. the bench (DONE-WHEN 5) ----------

test('the bench prints one JSON line with the row\'s measured keys', () => {
  const out = execFileSync(process.execPath, ['pieces/summary-delta/bench.mjs'],
    { cwd: fileURLToPath(new URL('../', import.meta.url)), encoding: 'utf8' });
  const lines = out.trim().split('\n');
  assert.equal(lines.length, 1, `one line only, got: ${out}`);
  const row = JSON.parse(lines[0]);
  assert.equal(row.piece, 'summary-delta');
  assert.ok(Number.isInteger(row.pairs) && row.pairs >= 4, `pairs diffed: ${row.pairs}`);
  assert.ok(Number.isInteger(row.slots_changed) && row.slots_changed >= 0, 'slots changed');
  assert.ok(Number.isInteger(row.gaps) && row.gaps >= 0, 'gaps counted');
  assert.equal(row.gap_count, row.gaps);
  assert.ok(Number.isFinite(row.ms_per_1000) && row.ms_per_1000 > 0, `ms per 1,000 deltas: ${row.ms_per_1000}`);
  assert.equal(row.ms_per_1000_deltas, row.ms_per_1000);
  assert.ok(typeof row.line === 'string' && row.line.length <= MAX_LINE_CHARS, 'a bounded example line rides along');
});