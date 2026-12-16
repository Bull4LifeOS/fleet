// The move registry: every lever of the world as a move with a preview and the four hard refusals.
//
// A move is a real command rendered as text. This module never runs a command: there is no process
// launcher here at all, so a preview is evidence of intent, never an effect. The exported `preview`
// runs the gates in order — move lookup, hard-line scan, args schema — and only then renders, so a
// refused move is refused *before* its preview exists. `refusal(id, args)` returns null when a move
// may preview, or {code, line, reason} naming why not; the reason never quotes the offending value.
//
// The four hard lines (world_lab/README.md: "money, key values, the live bot, a new public post or
// account") fail closed: a word from a line anywhere in an arg name or value refuses the move, even
// under an undeclared extra arg. That strictness is deliberate — a registry that renders commands for
// a lead agent must refuse first and let a human rephrase, never render first and explain later.
import { REGION_IDS } from '../../src/feed/contract.js';

const REASONS = {
  money: 'hard line: money or a payment',
  key_value: 'hard line: a key value',
  live_bot: 'hard line: the live bot or its orders',
  public_post: 'hard line: a new public post or account',
};
const ref = (code, line, reason) => ({ code, line, reason });
const hard = (line) => ref('hard_line', line, REASONS[line]);

// Word shapes reused from the house rules: the human-only topics in superleader/dm_rules.py, the
// key-label shapes in superleader/notice_redact.py, and the deny shapes in test/privacy.test.mjs.
// Matching is by word family (stem or exact set), so plurals, gerunds and fused forms refuse too:
// "payments", "publishing", "livebot" are the same hard line as their singular. Fail-closed
// includes near misses such as "payload" (pay family) and "bottle" (bot substring); the one
// exemption is "robot", a seat name, which is not the bot.
const MONEY_STEMS = ['payment', 'payout', 'payroll', 'pric', 'charg', 'purchas', 'invoic', 'amount', 'wallet', 'money', 'billing'];
const MONEY_EXACT = new Set(['pay', 'pays', 'paying', 'paid', 'bill', 'bills', 'dollar', 'dollars', 'usd', 'eur', 'gbp', 'cent', 'cents', 'fund', 'funds', 'funding']);
const KEY_STEMS = ['secret', 'token', 'password', 'passwd', 'authorization', 'credential'];
const ACCOUNT_VERBS = ['creat', 'open', 'new', 'register', 'sign', 'mak', 'add'];
const KEY_VALUE_PATTERNS = [
  /\b(?:sk|ghp|gho|xoxb|xoxp)[-_][A-Za-z0-9_-]{8,}/i, // token prefixes, dash or underscore (privacy.test.mjs)
  /\b[A-Z][A-Z0-9_]*(?:_API_KEY|_KEY_ID|_KEY_SECRET|_SECRET)\b/, // key names (privacy.test.mjs)
  /\b[0-9a-fA-F]{32,}\b/, // long hex runs (dm_rules.py key shapes)
  /[A-Za-z0-9+/]{40,}={0,2}/, // long base64-ish runs (dm_rules.py key shapes)
];
const hasStem = (token, stems) => stems.some((s) => token.startsWith(s));
const moneyToken = (t) => MONEY_EXACT.has(t) || hasStem(t, MONEY_STEMS);
const keyToken = (t) => hasStem(t, KEY_STEMS);
const botToken = (t) => t.includes('bot') && t !== 'robot' && t !== 'robots';
const orderToken = (t) => t.startsWith('order');

// Split a key or value into lowercase word tokens: snake_case, dashes and camelCase all separate.
const tokensOf = (text) =>
  String(text)
    .replace(/([a-z0-9])([A-Z])/g, '$1 $2')
    .toLowerCase()
    .split(/[^a-z0-9]+/)
    .filter(Boolean);

const hasPair = (tokens, a, b) => tokens.some((t, i) => t === a && tokens[i + 1] === b);

// Every arg name and string value, at any depth, so a plant nested in an object still refuses.
// The seen set keeps a cyclic args object a refusal, never a stack overflow.
function collect(args, keys, values, seen = new Set()) {
  if (seen.has(args)) return;
  seen.add(args);
  for (const [k, v] of Object.entries(args)) {
    keys.push(k);
    if (typeof v === 'string') values.push(v);
    else if (v && typeof v === 'object') collect(v, keys, values, seen);
  }
}

function keyLine(key) {
  const tokens = tokensOf(key);
  const lower = key.toLowerCase();
  if (
    /api[_.\-]?key/.test(lower) || tokens.some(keyToken) || tokens.includes('key') || tokens.includes('keyvalue') ||
    hasPair(tokens, 'api', 'key') || hasPair(tokens, 'key', 'value')
  ) return 'key_value';
  if (tokens.some(moneyToken)) return 'money';
  if (tokens.some((t) => botToken(t) || orderToken(t))) return 'live_bot';
  if (tokens.some((t) => t.startsWith('publish') || (t.startsWith('public') && t.includes('post'))) || tokens.some((t) => t.includes('account'))) return 'public_post';
  return null;
}

function valueLine(raw) {
  const tokens = tokensOf(raw);
  // A key word as a whole word in free text ("token abc123", "my password is …") or glued to a
  // value ("api_key=…") is a key value, as are the fused labels keyLine refuses as arg names
  // ("apikey abc123", "keyvalue abc123"). A compound id such as a job named token_split is not:
  // its whitespace word is neither the bare key word nor a key=value pair.
  const words = raw.split(/\s+/).map((w) => w.toLowerCase().replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, ''));
  if (
    KEY_VALUE_PATTERNS.some((rx) => rx.test(raw)) || /api[_.\-]?key/i.test(raw) ||
    tokens.includes('keyvalue') ||
    hasPair(tokens, 'api', 'key') || hasPair(tokens, 'key', 'value') ||
    words.some((w) => KEY_STEMS.some((s) => w === s || w === `${s}s`))
  ) return 'key_value';
  if (/[$€£¥]\s?-?\d/.test(raw) || tokens.some(moneyToken)) return 'money';
  if (tokens.some((t) => botToken(t) || orderToken(t))) return 'live_bot';
  const accountMade = tokens.some((t) => t.includes('account')) &&
    tokens.some((t) => ACCOUNT_VERBS.some((s) => t.startsWith(s) || t.includes(s)));
  if (
    tokens.some((t) => t.startsWith('publish') || (t.startsWith('public') && t.includes('post'))) || accountMade ||
    ((tokens.includes('public') || tokens.includes('publicly')) && tokens.some((t) => t.startsWith('post')))
  ) return 'public_post';
  return null;
}

// POSIX single-quoting for display: bare when safe, otherwise single-quoted with '\'' escapes.
// The preview is a copy-pasteable command line; a future runner must still pass an argv array.
const quote = (value) => {
  const s = String(value);
  if (/^[A-Za-z0-9_@%+=:,./-]+$/.test(s)) return s;
  return "'" + s.replace(/'/g, "'\\''") + "'";
};

const TOKEN = /^[A-Za-z0-9][A-Za-z0-9_.\-]*$/;
const BRANCH = /^[A-Za-z0-9][A-Za-z0-9_.\-/]*$/;
const boolText = (v) => (v === true || v === 'true' || v === 'on' || v === 'TRUE' || v === 'ON' ? 'true' : 'false');

const str = (pattern) => ({ type: 'string', required: true, pattern });
const text = { type: 'text', required: true };
const enumOf = (values) => ({ type: 'enum', required: true, values: Object.freeze([...values]) });

// Renderers live in a side map, never on the entry: entry.preview is wired below to the same
// gated `preview(id, args)`, so no exported path renders a refused move — not even cc.publish,
// whose intrinsic hard line makes its renderer unreachable through either door.
const RENDERERS = new Map();
function def(id, region, tool, args, render, undo = null, hardLine = null) {
  for (const spec of Object.values(args)) Object.freeze(spec);
  const frozenArgs = Object.freeze(args);
  const entry = { id, region, tool, args: frozenArgs, schema: frozenArgs, preview: null, undo, hardLine };
  RENDERERS.set(entry, render);
  return entry;
}

export const moves = Object.freeze([
  def('b4l_run.submit', 'R6', 'b4l_run', { row: str(TOKEN) }, (a) => `b4l_run submit ${quote(a.row)}`, 'b4l_run.cancel'),
  def('b4l_run.log', 'R6', 'b4l_run', { run: str(TOKEN) }, (a) => `b4l_run log ${quote(a.run)}`),
  def('b4l_run.cancel', 'R6', 'b4l_run', { run: str(TOKEN) }, (a) => `b4l_run cancel ${quote(a.run)}`),
  def('cc.say', 'R1', 'cc', { to: str(TOKEN), text }, (a) => `cc say ${quote(a.to)} ${quote(a.text)}`),
  def('cc.publish', 'R1', 'cc', { text }, (a) => `cc publish ${quote(a.text)}`, null, 'public_post'),
  def('route_row', 'R8', 'route_row', { row: str(TOKEN), seat: str(TOKEN) }, (a) => `route_row ${quote(a.row)} ${quote(a.seat)}`),
  def('ready_post', 'R8', 'ready_post', { row: str(TOKEN), branch: str(BRANCH), sha: str(/^[0-9a-fA-F]{7,12}$/) },
    (a) => `ready_post ${quote(a.row)} ${quote(a.branch)} ${quote(a.sha)}`),
  def('land', 'R8', 'land', { row: str(TOKEN), branch: str(BRANCH) }, (a) => `land ${quote(a.row)} ${quote(a.branch)}`),
  def('site_jobs.set_enabled', 'R3', 'site_jobs', { job: str(TOKEN), enabled: { type: 'boolean', required: true } },
    (a) => `site_jobs --set enabled ${quote(a.job)} ${boolText(a.enabled)}`, 'site_jobs.set_enabled'),
  def('agent.restart', 'R4', 'agent', { agent: str(TOKEN) }, (a) => `agent restart ${quote(a.agent)}`),
  def('agent.pause', 'R4', 'agent', { agent: str(TOKEN) }, (a) => `agent pause ${quote(a.agent)}`),
  def('agent.wake', 'R4', 'agent', { agent: str(TOKEN) }, (a) => `agent wake ${quote(a.agent)}`),
  def('gpu_loop.pace', 'R7', 'gpu_loop', { machine: str(TOKEN), pace: enumOf(['eco', 'slow', 'normal', 'fast']) },
    (a) => `gpu_loop pace ${quote(a.machine)} ${quote(a.pace)}`),
  def('burst.on', 'R6', 'burst', {}, () => 'burst on', 'burst.off'),
  def('burst.off', 'R6', 'burst', {}, () => 'burst off', 'burst.on'),
  def('phone.pause', 'R5', 'phone', { phone: str(TOKEN) }, (a) => `phone pause ${quote(a.phone)}`, 'phone.resume'),
  def('phone.resume', 'R5', 'phone', { phone: str(TOKEN) }, (a) => `phone resume ${quote(a.phone)}`, 'phone.pause'),
]);

for (const m of moves) {
  const id = m.id;
  m.preview = (args) => preview(id, args); // gated identically to the exported preview
  if (!REGION_IDS.includes(m.region)) throw new Error(`move ${m.id}: region ${m.region} is not in the contract`);
  Object.freeze(m);
}
const byIdMap = new Map(moves.map((m) => [m.id, m]));
for (const m of moves) {
  if (m.undo !== null && !byIdMap.has(m.undo)) throw new Error(`move ${m.id}: undo ${m.undo} is not a registered move`);
}

// Schema validation on already-hardline-clean args. Returns {args} normalized, or {refusal}.
function validate(move, args) {
  for (const [field, spec] of Object.entries(move.args)) {
    if (args[field] === undefined && spec.required) return { refusal: ref('missing_arg', null, `missing arg: ${field}`) };
  }
  for (const key of Object.keys(args)) {
    // hasOwn, not `in`: inherited names (`__proto__`, `constructor`) are extra args, never fields.
    if (!Object.hasOwn(move.args, key)) return { refusal: ref('extra_arg', null, `unexpected arg: ${key}`) };
  }
  const out = {};
  for (const [field, spec] of Object.entries(move.args)) {
    const v = args[field];
    if (v === undefined) continue;
    if (spec.type === 'boolean') {
      const canonical = v === true || v === false ? String(v) : typeof v === 'string' ? boolText(v) : null;
      const okWord = typeof v === 'string' && ['true', 'false', 'on', 'off', 'TRUE', 'FALSE', 'ON', 'OFF'].includes(v);
      if (canonical === null || (typeof v === 'string' && !okWord)) return { refusal: ref('invalid_arg', null, `invalid arg: ${field}`) };
      out[field] = canonical;
      continue;
    }
    if (typeof v !== 'string' || v.trim() === '') return { refusal: ref('invalid_arg', null, `invalid arg: ${field}`) };
    if (/[\u0000-\u001f\u007f]/.test(v)) return { refusal: ref('invalid_arg', null, `invalid arg: ${field}`) };
    if (spec.type === 'enum' && !spec.values.includes(v)) return { refusal: ref('invalid_arg', null, `invalid arg: ${field}`) };
    if (spec.pattern && !spec.pattern.test(v)) return { refusal: ref('invalid_arg', null, `invalid arg: ${field}`) };
    if (spec.type === 'string' && v.includes('..')) return { refusal: ref('invalid_arg', null, `invalid arg: ${field}`) };
    out[field] = v;
  }
  return { args: out };
}

/**
 * Why a move may not preview, or null when it may. Hard lines are scanned before the args
 * schema, on names and values at any depth, so the reason names the hard line even when the
 * same args also break the schema. The never-echoed reason is safe to show in the Suite.
 */
export function refusal(id, args) {
  const move = typeof id === 'string' ? byIdMap.get(id) : undefined;
  if (!move) return ref('unknown_move', null, `unknown move: ${String(id)}`);
  const given = args === undefined ? {} : args;
  if (!given || typeof given !== 'object' || Array.isArray(given)) {
    return ref('invalid_args', null, 'args must be an object of named values');
  }
  if (move.hardLine) return hard(move.hardLine);
  if (move.region === 'R2') return hard('live_bot'); // the bot region is read-only in the contract
  const keys = [];
  const values = [];
  collect(given, keys, values);
  for (const key of keys) {
    const line = keyLine(key);
    if (line) return hard(line);
  }
  for (const value of values) {
    const line = valueLine(value);
    if (line) return hard(line);
  }
  return validate(move, given).refusal ?? null;
}

/**
 * The exact command line a move would run, or null when refused. Rendering happens only after
 * `refusal` passes, with schema-normalized args; this module runs nothing.
 */
export function preview(id, args) {
  if (refusal(id, args) !== null) return null;
  const move = byIdMap.get(id);
  const checked = validate(move, args === undefined ? {} : args);
  return RENDERERS.get(move)(checked.args);
}
