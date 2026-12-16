// The ask-card piece (world_lab/pieces/ask-card): one admin ask expanded to a privacy-capped detail
// card. Rules under test (see pieces/ask-card/README.md): at most 80 chars of ask text, no planted
// private string ($ figures, email shapes, tokens, account ids, long text) in ANY card field, age at
// a pinned read time (undated never aged 0), state/owner/link reconciling with the fixture, a missing
// link reading 'no reader yet', and explicit truncation with the original length bucket.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {
  TEXT_CAP, NO_READER_YET, scrubText, lengthBucket, askCard, buildAskCards, snapshotAskCards,
} from '../pieces/ask-card/ask-card.mjs';

const snap = JSON.parse(readFileSync(new URL('../data/snapshot/world.json', import.meta.url), 'utf8'));

const PINNED = '2026-12-16T12:00:00.000Z';
const PINNED_MS = Date.parse(PINNED);

// A rich generic ask: every field the brief names, pinned exactly 24h after its timestamp.
const rich = (over = {}) => ({
  id: 'ask-1',
  text: 'please review the morning board',
  state: 'claimed',
  owner: 'seat-x',
  linked_row: 't_11111111111111111111',
  created_at: '2026-12-15T12:00:00.000Z',
  ...over,
});

// Obviously-fake plants, in the style of test/privacy.test.mjs's self-check plants. They are built
// at runtime (sent-back fix, burst_lander round 1) so no source line holds a literal email-shaped,
// $-figure, token or account string; the runtime values are exactly the plants asserted absent
// below, and the source-scan test at the end of this file keeps it that way.
const AT = String.fromCharCode(64);
const DOLLAR = String.fromCharCode(36);
const EMAIL = 'planted.person' + AT + 'example.test';
const MONEY = DOLLAR + ' 12,345';
const TOKEN = 'sk' + '-' + 'abcdefghijk';
const ACCOUNT = 'acct_' + '987654321';
const MARKER = 'ZZMARKERZZ'; // sits past the 80-char cap in the long-text plant

const DENY = {
  email: /[\w.+-]+@[\w-]+(?:\.[\w-]+)*/,
  money: /\$\s?-?\d/,
  ipv4: /\b\d{1,3}(?:\.\d{1,3}){3}\b/,
  token: /\b(?:sk|ghp|gho|xoxb|xoxp)-[A-Za-z0-9_-]{8,}/,
  keyname: /\b[A-Z][A-Z0-9_]*(?:_API_KEY|_KEY_ID|_KEY_SECRET|_SECRET)\b/,
  account: /\bacct[_-]?\d/i,
};

test('a rich ask reconciles age, state, owner, link and text exactly', () => {
  const card = askCard(rich(), PINNED);
  assert.deepEqual(card, {
    id: 'ask-1',
    text: 'please review the morning board',
    truncated: false,
    original_length_bucket: '<=80',
    age_h: 24,
    dated: true,
    state: 'claimed',
    owner: 'seat-x',
    linked_row: 't_11111111111111111111',
  });
  // The pinned read time may also arrive as epoch ms or a Date: same card.
  assert.deepEqual(askCard(rich(), PINNED_MS), card);
  assert.deepEqual(askCard(rich(), new Date(PINNED_MS)), card);
  // Half an hour is 0.5h; 100 minutes rounds to the snapshot's 1-decimal age_h.
  assert.equal(askCard(rich({ created_at: '2026-12-16T11:30:00.000Z' }), PINNED).age_h, 0.5);
  assert.equal(askCard(rich({ created_at: '2026-12-16T10:20:00.000Z' }), PINNED).age_h, 1.7);
});

test('field fallbacks follow the live quest shape and precedence', () => {
  // Quest shape: title/status/assignee/age_h, no timestamp, no link.
  const questCard = askCard({
    id: 't_abc', title: 'file the board rows', status: 'todo', assignee: 'seat-y', age_h: 3.2,
  }, PINNED);
  assert.equal(questCard.text, 'file the board rows');
  assert.equal(questCard.state, 'todo');
  assert.equal(questCard.owner, 'seat-y');
  assert.equal(questCard.age_h, 3.2, 'age_h carries the age when no timestamp exists');
  assert.equal(questCard.dated, true);
  // owner beats assignee, state beats status, text beats title; a timestamp beats age_h.
  assert.equal(askCard(rich({ assignee: 'seat-y', status: 'todo' }), PINNED).owner, 'seat-x');
  assert.equal(askCard(rich({ assignee: 'seat-y', status: 'todo' }), PINNED).state, 'claimed');
  assert.equal(askCard({ title: 'the title', assigned_to: 'seat-z' }, PINNED).owner, 'seat-z');
  assert.equal(askCard({ text: 42, title: 'the title' }, PINNED).text, 'the title', 'a non-string text field never shadows title');
  assert.equal(askCard({ text: '', title: 'the title' }, PINNED).text, 'the title', 'an empty text field never shadows title');
  // snapshotAskCards: an empty snapshot.at falls back to the quest feed's own cut time.
  const wrapped = snapshotAskCards({ quests: [rich()], at: '', sources: { quests: { at: PINNED } } });
  assert.equal(wrapped.cards[0].age_h, 24);
  assert.equal(askCard(rich({ age_h: 999 }), PINNED).age_h, 24, 'pinned timestamp wins over age_h');
  assert.equal(askCard({ id: 'a2', ask_id: 'a1', text: 'x' }, PINNED).id, 'a2');
  // An empty-string owner falls through to the next naming field.
  assert.equal(askCard({ owner: '', assignee: 'seat-y', text: 'x' }, PINNED).owner, 'seat-y');
  // A link may name itself as a string field, an {id} object, or a later fallback field.
  assert.equal(askCard({ text: 'x', linked_row: { id: 't_obj' } }, PINNED).linked_row, 't_obj');
  assert.equal(askCard({ text: 'x', linked_row: '', quest_id: 'q9' }, PINNED).linked_row, 'q9');
  assert.equal(askCard({ text: 'x', row_id: 'r7' }, PINNED).linked_row, 'r7');
  // Missing pieces read as null, never as an invented empty string.
  const bare = askCard({ text: 'hi' }, PINNED);
  assert.equal(bare.id, null);
  assert.equal(bare.state, null);
  assert.equal(bare.owner, null);
});

test('planted private strings survive in no card field, over the whole card JSON', () => {
  const longText = `${'filler words here '.repeat(8)}${MARKER} ${EMAIL} ${MONEY}`;
  const card = askCard({
    id: `ask ${EMAIL}`,
    text: `write to ${EMAIL} about ${MONEY} or ${TOKEN} or ${ACCOUNT} at 10.9.8.7 :: ${longText}`,
    state: MONEY,
    owner: EMAIL,
    linked_row: TOKEN,
    created_at: '2026-12-16T00:00:00.000Z',
  }, PINNED);
  const json = JSON.stringify(card);
  for (const plant of [EMAIL, 'planted.person', AT + 'example', MONEY, DOLLAR + ' 12', TOKEN, ACCOUNT,
    '987654321', '10.9.8.7', MARKER]) {
    assert.ok(!json.includes(plant), `plant survived: ${plant}`);
  }
  for (const [kind, rx] of Object.entries(DENY)) assert.ok(!rx.test(json), `deny shape survived: ${kind}`);
  assert.equal(card.owner, '<email>');
  assert.equal(card.state, '<money>');
  assert.equal(card.linked_row, '<token>');
  assert.ok(!card.id.includes(AT), 'the id field is scrubbed too');
  // Every string field of the card is at most 80 chars.
  for (const [k, v] of Object.entries(card)) {
    if (typeof v === 'string') assert.ok(v.length <= TEXT_CAP, `${k} exceeds 80 chars`);
  }
  assert.equal(TEXT_CAP, 80);
});

test('scrubText replaces each private shape and hard-cuts at the cap', () => {
  assert.equal(scrubText(`to ${EMAIL} now`), 'to <email> now');
  assert.equal(scrubText(`cost ${MONEY} total`), 'cost <money> total');
  assert.equal(scrubText('at 10.9.8.7 today'), 'at <host> today');
  assert.equal(scrubText('C:\\secret\\path here'), '<path> here');
  assert.equal(scrubText('the FOO_API_KEY value'), 'the <key> value');
  assert.equal(scrubText(`key ${TOKEN} end`), 'key <token> end');
  assert.equal(scrubText(`id ${ACCOUNT} end`), 'id <account> end');
  // Widened variants a plant cannot slip through by dropping a separator or the symbol. Each
  // runtime string equals the literal variant named here; they are concatenated so the source
  // holds no literal private shape (see the plants block above).
  assert.equal(scrubText('cost ' + DOLLAR + '.50 total'), 'cost <money> total');
  assert.equal(scrubText('cost USD' + ' 12345 total'), 'cost <money> total');
  assert.equal(scrubText('mail "a b"' + AT + 'example.com now'), 'mail <email> now');
  assert.equal(scrubText('key ' + 'sk' + '-abc123 end'), 'key <token> end');
  assert.equal(scrubText('key ' + 'sk' + 'abcdefghijk end'), 'key <token> end');
  assert.equal(scrubText('id acct' + '987654321 end'), 'id <account> end');
  assert.equal(scrubText('id account' + ' 987654321 end'), 'id <account> end');
  assert.equal(scrubText('card 9876' + ' 5432 1098 end'), 'card <account> end');
  assert.equal(scrubText('id 550e8400' + '-e29b-41d4-a716-446655440000 end'), 'id <token> end');
  assert.equal(scrubText('x'.repeat(100)).length, 80);
  assert.equal(scrubText('x'.repeat(100), 10), 'x'.repeat(10));
  // An email straddling the 80-char cut is still replaced whole (scrub runs before the cut).
  const straddler = scrubText(`${'x'.repeat(76)} ${EMAIL} tail`);
  assert.ok(!straddler.includes(AT));
  assert.ok(straddler.length <= 80);
  assert.equal(scrubText(null), '');
  assert.equal(scrubText(undefined), '');
  assert.equal(scrubText({}), '');
  assert.equal(scrubText(42), '42');
});

test('truncation is explicit: flag, original length bucket, never the full text', () => {
  const exact = askCard({ text: 'x'.repeat(80) }, PINNED);
  assert.equal(exact.truncated, false);
  assert.equal(exact.original_length_bucket, '<=80');
  assert.equal(exact.text, 'x'.repeat(80));
  const over = askCard({ text: 'x'.repeat(81) }, PINNED);
  assert.equal(over.truncated, true);
  assert.equal(over.original_length_bucket, '81-160');
  assert.equal(over.text, 'x'.repeat(80));
  assert.ok(!JSON.stringify(over).includes('x'.repeat(81)), 'the full text never appears');
  const long = askCard({ text: 'word '.repeat(60) }, PINNED);
  assert.equal(long.truncated, true);
  assert.equal(long.original_length_bucket, '161-320');
  assert.equal(long.text.length, 80);
  assert.equal(long.text, 'word '.repeat(60).slice(0, 80));
  const huge = askCard({ text: 'y'.repeat(400) }, PINNED);
  assert.equal(huge.truncated, true);
  assert.equal(huge.original_length_bucket, '>320');
  // The bucket ladder itself, at every boundary.
  assert.equal(lengthBucket(0), '<=80');
  assert.equal(lengthBucket(80), '<=80');
  assert.equal(lengthBucket(81), '81-160');
  assert.equal(lengthBucket(160), '81-160');
  assert.equal(lengthBucket(161), '161-320');
  assert.equal(lengthBucket(320), '161-320');
  assert.equal(lengthBucket(321), '>320');
  assert.equal(lengthBucket(100000), '>320');
});

test('an ask with no usable time is undated and never aged 0', () => {
  const cases = [
    askCard({ text: 'x' }, PINNED),
    askCard({ text: 'x', created_at: 'not-a-date' }, PINNED),
    askCard({ text: 'x', created_at: null }, PINNED),
    askCard({ text: 'x', created_at: '2026-99-99T99:99:99Z' }, PINNED),
    askCard({ text: 'x', created_at: '' }, PINNED),
    askCard(rich(), 'not-a-time'), // pinned read time unparseable, no age_h to fall back on
    askCard(rich(), undefined),
    askCard(rich(), NaN),
  ];
  for (const card of cases) {
    assert.equal(card.age_h, null, 'undated age is null, never 0');
    assert.equal(card.dated, false);
  }
  const { counts } = buildAskCards([
    { text: 'x' },
    { text: 'x', created_at: 'garbage' },
    rich(),
    { text: 'x', created_at: '2026-12-15T12:00:00.000Z' },
  ], PINNED);
  assert.equal(counts.undated, 2);
  assert.equal(counts.asks, 4);
  // A future timestamp is dated and clamped to 0 — distinguishable from undated.
  const future = askCard(rich({ created_at: '2026-12-17T12:00:00.000Z' }), PINNED);
  assert.equal(future.age_h, 0);
  assert.equal(future.dated, true);
  // An unparseable timestamp still falls back to a finite age_h when the record carries one.
  const fallback = askCard({ text: 'x', created_at: 'garbage', age_h: 5 }, PINNED);
  assert.equal(fallback.age_h, 5);
  assert.equal(fallback.dated, true);
});

test('a missing link reads no reader yet and is counted', () => {
  assert.equal(NO_READER_YET, 'no reader yet');
  for (const ask of [
    { text: 'x' },
    { text: 'x', linked_row: '' },
    { text: 'x', linked_row: '   ', quest_id: '' },
    { text: 'x', linked_row: null },
    { text: 'x', linked_row: {} },
  ]) {
    assert.equal(askCard(ask, PINNED).linked_row, 'no reader yet');
  }
  const { cards, counts } = buildAskCards([
    { text: 'x' },
    rich(),
    { text: 'x', quest_id: 'q9' },
    { text: 'x', linked_row: '' },
  ], PINNED);
  assert.deepEqual(cards.map((c) => c.linked_row),
    ['no reader yet', 't_11111111111111111111', 'q9', 'no reader yet']);
  assert.equal(counts.no_link, 2);
  assert.equal(counts.asks, 4);
});

test('batch counts reconcile against a plain recount over the input', () => {
  const asks = [
    rich({ text: 'short' }),
    rich({ id: 'a2', text: 'x'.repeat(200), created_at: 'garbage' }),
    { id: 'a3', title: 'quest shaped', status: 'claimed', assignee: 'seat-y', age_h: 2 },
    { id: 'a4', text: 'no time no link' },
    null,
  ];
  const { cards, counts } = buildAskCards(asks, PINNED);
  assert.equal(cards.length, asks.length, 'every input entry is carded exactly once, in order');
  assert.deepEqual(cards.map((c) => c.id), ['ask-1', 'a2', 'a3', 'a4', null]);
  assert.deepEqual(counts, { asks: 5, truncated: 1, undated: 3, no_link: 3 });
  assert.equal(counts.truncated, cards.filter((c) => c.truncated).length);
  assert.equal(counts.undated, cards.filter((c) => c.dated === false).length);
  assert.equal(counts.no_link, cards.filter((c) => c.linked_row === NO_READER_YET).length);
  // Malformed entries become empty cards; a non-array input is an empty batch, never a crash.
  for (const bad of [undefined, null, 'nope', 42, {}]) {
    assert.deepEqual(buildAskCards(bad, PINNED),
      { cards: [], counts: { asks: 0, truncated: 0, undated: 0, no_link: 0 } }, String(bad));
  }
  const empty = askCard(null, PINNED);
  assert.equal(empty.text, '');
  assert.equal(empty.age_h, null);
  assert.equal(empty.linked_row, 'no reader yet');
});

test('the real snapshot cards match a plain recount', () => {
  const { cards, counts } = snapshotAskCards(snap);
  assert.equal(cards.length, snap.quests.length);
  assert.equal(counts.asks, snap.quests.length);
  assert.equal(counts.truncated, snap.quests.filter((q) => q.title.length > 80).length);
  assert.equal(counts.undated, snap.quests.filter((q) => typeof q.age_h !== 'number').length);
  assert.equal(counts.no_link, snap.quests.length, 'no quest names a linked row');
  const bucketFor = (n) => (n <= 80 ? '<=80' : n <= 160 ? '81-160' : n <= 320 ? '161-320' : '>320');
  cards.forEach((card, i) => {
    const q = snap.quests[i];
    assert.equal(card.id, q.id);
    assert.equal(card.text, q.title.slice(0, 80), q.id);
    assert.equal(card.truncated, q.title.length > 80, q.id);
    assert.equal(card.original_length_bucket, bucketFor(q.title.length), q.id);
    assert.equal(card.age_h, q.age_h, q.id);
    assert.equal(card.dated, true, q.id);
    assert.equal(card.state, q.status, q.id);
    assert.equal(card.owner, q.assignee || null, q.id);
    assert.equal(card.linked_row, 'no reader yet', q.id);
  });
  const json = JSON.stringify(cards);
  for (const [kind, rx] of Object.entries(DENY)) assert.ok(!rx.test(json), `snapshot deny: ${kind}`);
});

test('source files hold no literal email-shaped or money-shaped plant', () => {
  // Sent-back fix (burst_lander round 1): a lander scan flagged literal email shapes in the bench
  // and this test. The planted privates above stay runtime-built values only (see the fix); this
  // committed check re-scans every piece source plus this test file so a literal cannot return.
  // Both detector patterns are built at runtime, so this file holds no matching literal itself.
  const at = String.fromCharCode(64);
  const dollar = String.fromCharCode(36);
  // Email: dot in the domain not required (the DENY shape). Money: plain digit or dot-form cents.
  const emailRx = new RegExp('[\\w.+-]+' + at + '[\\w-]+');
  const moneyRx = new RegExp(dollar + '\\s?-?(?:\\d|\\.\\d)');
  for (const rel of ['../pieces/ask-card/ask-card.mjs', '../pieces/ask-card/bench.mjs',
    '../pieces/ask-card/README.md', '../pieces/ask-card/GATES.md', './ask-card.test.mjs']) {
    const src = readFileSync(new URL(rel, import.meta.url), 'utf8');
    assert.ok(!emailRx.test(src), `email-shaped literal in ${rel}`);
    assert.ok(!moneyRx.test(src), `money-shaped literal in ${rel}`);
  }
});

test('cards are stable and the input is never mutated', () => {
  const asks = [rich(), rich({ id: 'a2', text: EMAIL })];
  const before = JSON.stringify(asks);
  const a = buildAskCards(asks, PINNED);
  const b = buildAskCards(asks, PINNED);
  assert.deepEqual(a, b);
  assert.equal(JSON.stringify(asks), before, 'the input asks are never mutated');
});

test('a natural account id (keyword + id word + digits) scrubs to <account>', () => {
  // The phone-review defect (fix row t_261216073239cd0a7c): a natural account identifier puts the
  // word `id` between the keyword and the digits, and the keyword-then-digit shape misses it, so
  // the digits leaked through every card field unchanged. The plants are runtime-built like every
  // other private in this file (the sent-back-fix convention, see the source-scan test).
  const natural = 'account id ' + '987654321';
  // The whole identifier, keyword to last digit, becomes the one placeholder.
  assert.equal(scrubText(`see ${natural} today`), 'see <account> today');
  assert.equal(scrubText('acct id ' + '987654321 end'), '<account> end');
  // The same family through every separator, and with the digits glued to the id word.
  assert.equal(scrubText('acct-id ' + '987654321 end'), '<account> end');
  assert.equal(scrubText('acct_id ' + '987654321 end'), '<account> end');
  assert.equal(scrubText('id account id2 end'), 'id <account> end');
  // Scrub runs before the 80-char cut, so no card field can carry the digits.
  const card = askCard({
    id: `ask ${natural}`,
    text: `see ${natural} today`,
    state: `held ${natural}`,
    owner: natural,
    linked_row: `row ${natural}`,
    created_at: '2026-12-15T12:00:00.000Z',
  }, PINNED);
  const json = JSON.stringify(card);
  assert.ok(!json.includes('987654321'), 'the natural account digits reached a card field');
  assert.equal(card.text, 'see <account> today');
  assert.equal(card.owner, '<account>');
  assert.equal(card.state, 'held <account>');
  assert.equal(card.linked_row, 'row <account>');
  for (const [k, v] of Object.entries(card)) {
    if (typeof v === 'string') assert.ok(v.length <= TEXT_CAP, `${k} exceeds 80 chars`);
  }
  // The keyword stays a whole word and a digit must still follow: the fix adds no false positives.
  assert.equal(scrubText('the accounting ledger id list'), 'the accounting ledger id list');
  assert.equal(scrubText('accounting 5 units'), 'accounting 5 units');
  assert.equal(scrubText('the account id is unknown'), 'the account id is unknown');
});

test('a punctuated account identifier (id word, colon, equals, separator runs) scrubs to <account>', () => {
  // The phone-review defect (fix row t_2612161012276cbc76): the widened ACCOUNT_ID still let the
  // punctuated spellings of the very shape it was added for through unscrubbed — (?:[-_ ]?id)*
  // cannot step over `:` or `=`, and the trailing [-_ ]? admits only ONE `-`/`_`/space before the
  // digits — so `account id: 987654321`, `account_id=987654321`, `account id - 987654321` and a
  // double-spaced `account id  987654321` kept their digits in every card field. The plants are
  // runtime-built like every other private in this file (the sent-back-fix convention, see the
  // source-scan test).
  const digits = '987654321';
  const spellings = [
    'account id: ' + digits,
    'account_id=' + digits,
    'account id - ' + digits,
    'account id  ' + digits,
    'acct: ' + digits,
    'acct=' + digits,
    'account: ' + digits,
    'account id--' + digits,
  ];
  // The whole identifier, keyword to last digit, becomes the one placeholder.
  for (const s of spellings) {
    const out = scrubText(`see ${s} today`);
    assert.equal(out, 'see <account> today', s);
    assert.ok(!out.includes(digits), s);
  }
  // Scrub runs before the 80-char cut, so no card field can carry the digits.
  const card = askCard({
    id: 'ask account id: ' + digits,
    text: 'ref account_id=' + digits,
    state: 'held account id - ' + digits,
    owner: 'account id  ' + digits,
    linked_row: 'row acct: ' + digits,
    created_at: '2026-12-15T12:00:00.000Z',
  }, PINNED);
  const json = JSON.stringify(card);
  assert.ok(!json.includes(digits), 'the punctuated account digits reached a card field');
  assert.equal(card.text, 'ref <account>');
  assert.equal(card.owner, '<account>');
  assert.equal(card.state, 'held <account>');
  assert.equal(card.linked_row, 'row <account>');
  for (const [k, v] of Object.entries(card)) {
    if (typeof v === 'string') assert.ok(v.length <= TEXT_CAP, `${k} exceeds 80 chars`);
  }
  // The keyword stays a whole word and a digit must still follow: the fix adds no false positives.
  assert.equal(scrubText('the accounting ledger id list'), 'the accounting ledger id list');
  assert.equal(scrubText('accounting 5 units'), 'accounting 5 units');
  assert.equal(scrubText('the account id is unknown'), 'the account id is unknown');
});

test('a repeated-id account identifier (id id, id-id) scrubs to <account>', () => {
  // The phone-review defect (fix row t_261216152050ae5698): the optional id group accepted at most
  // one `id`, so repeated-id spellings of the account shape kept their digits in every card field.
  // Plants are runtime-built like every other private in this file (see the source-scan test).
  const digits = '987' + '654321';
  const spellings = [
    'account id id ' + digits,
    'account_id-id-' + digits,
    'acct id id id ' + digits,
    'account id - id - ' + digits,
    'account_id_id=' + digits,
    'account id id: ' + digits,
  ];
  // The whole identifier, keyword to last digit, becomes the one placeholder.
  for (const s of spellings) {
    const out = scrubText(`see ${s} today`);
    assert.equal(out, 'see <account> today', s);
    assert.ok(!out.includes(digits), s);
  }
  // Scrub runs before the 80-char cut, so no card field can carry the digits.
  const repeated = 'account id id ' + digits;
  const card = askCard({
    id: `ask ${repeated}`,
    text: `see ${repeated} today`,
    state: `held ${repeated}`,
    owner: repeated,
    linked_row: `row ${repeated}`,
    created_at: '2026-12-15T12:00:00.000Z',
  }, PINNED);
  const json = JSON.stringify(card);
  assert.ok(!json.includes(digits), 'the repeated-id account digits reached a card field');
  assert.equal(card.text, 'see <account> today');
  assert.equal(card.owner, '<account>');
  assert.equal(card.state, 'held <account>');
  assert.equal(card.linked_row, 'row <account>');
  for (const [k, v] of Object.entries(card)) {
    if (typeof v === 'string') assert.ok(v.length <= TEXT_CAP, `${k} exceeds 80 chars`);
  }
  // The keyword stays a whole word and a digit must still follow: the fix adds no false positives.
  assert.equal(scrubText('the accounting ledger id list'), 'the accounting ledger id list');
  assert.equal(scrubText('accounting 5 units'), 'accounting 5 units');
  assert.equal(scrubText('the account id id is unknown'), 'the account id id is unknown');
  assert.equal(scrubText('accounts id id 9'), 'accounts id id 9');
});

test('a repeated-id account identifier whose digits trail a non-final id word scrubs whole', () => {
  // This row (t_261216195054fd558d): the widened `(?:id[-_ =:]*)*` caps the match at the first
  // digit tail, so digits that appear after a NON-final id word survive — `account id id 9 id 10`
  // scrubs only `account id id 9` and `account id 100 id 200` only `account id 100`, leaving later
  // identifier digits in every card field. The whole identifier, keyword to last digit, must become
  // the one placeholder. Plants are runtime-built like every other private in this file (see the
  // source-scan test).
  const nine = '9';
  const ten = '1' + '0';
  const hundred = '1' + '00';
  const twoHundred = '2' + '00';
  const spellings = [
    'account id id ' + nine + ' id ' + ten,
    'account id ' + hundred + ' id ' + twoHundred,
    'acct id id ' + nine + ' id ' + ten,
    'account id id id ' + nine + ' id ' + ten,
  ];
  // The whole identifier, keyword to last digit, becomes the one placeholder.
  for (const s of spellings) {
    const out = scrubText(`see ${s} today`);
    assert.equal(out, 'see <account> today', s);
    assert.ok(!/\d/.test(out), 'no identifier digit survives: ' + s);
  }
  // Scrub runs before the 80-char cut, so no card field can carry the digits.
  const repeated = 'account id id ' + nine + ' id ' + ten;
  const card = askCard({
    id: `ask ${repeated}`,
    text: `see ${repeated} today`,
    state: `held ${repeated}`,
    owner: repeated,
    linked_row: `row ${repeated}`,
    created_at: '2026-12-15T12:00:00.000Z',
  }, PINNED);
  const json = JSON.stringify(card);
  assert.ok(!json.includes(nine) && !json.includes(ten), 'the repeated-id digits reached a card field');
  assert.equal(card.text, 'see <account> today');
  assert.equal(card.owner, '<account>');
  assert.equal(card.state, 'held <account>');
  assert.equal(card.linked_row, 'row <account>');
  for (const [k, v] of Object.entries(card)) {
    if (typeof v === 'string') assert.ok(v.length <= TEXT_CAP, `${k} exceeds 80 chars`);
  }
  // The keyword stays a whole word and a digit must still follow: the fix adds no false positives.
  assert.equal(scrubText('the accounting ledger id list'), 'the accounting ledger id list');
  assert.equal(scrubText('accounting 5 units'), 'accounting 5 units');
  assert.equal(scrubText('the account id id is unknown'), 'the account id id is unknown');
  assert.equal(scrubText('accounts id id 9'), 'accounts id id 9');
});
