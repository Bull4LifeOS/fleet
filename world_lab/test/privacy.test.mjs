// The repo is public: no committed world data may carry an IP, an email, a path, a key name, a token or a money figure
// (RUNNER-PRIVACY). engine also runs the Suite's scrub gate (with its private deny-list) before each snapshot commit.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const DATA = fileURLToPath(new URL('../data', import.meta.url));
const DENY = {
  ipv4: /\b\d{1,3}(?:\.\d{1,3}){3}\b/,
  email: /[\w.+-]+@[\w-]+\.[\w.]+/,
  winpath: /[A-Za-z]:[\\/]/,
  home: /\/(?:Users|home)\//,
  keyname: /\b[A-Z][A-Z0-9_]*(?:_API_KEY|_KEY_ID|_KEY_SECRET|_SECRET)\b/,
  token: /\b(?:sk|ghp|gho|xoxb|xoxp)-[A-Za-z0-9_-]{8,}/,
  money: /\$\s?-?\d/,
};

function files(dir) {
  return readdirSync(dir).flatMap((n) => {
    const p = join(dir, n);
    return statSync(p).isDirectory() ? files(p) : [p];
  });
}

test('no committed world data carries private text', () => {
  const hits = [];
  for (const f of files(DATA)) {
    const text = readFileSync(f, 'utf8');
    for (const [k, rx] of Object.entries(DENY)) if (rx.test(text)) hits.push(`${f}: ${k}`);
  }
  assert.deepEqual(hits, []);
});

test('the scan itself catches each kind (plants)', () => {
  const plants = { ipv4: 'at 10.1.2.3', email: 'a@b.co', winpath: 'C:\\x', home: '/Users/x/', keyname: 'FOO_API_KEY',
    token: 'sk-abcdefghijk', money: '$ 12' };
  for (const [k, s] of Object.entries(plants)) assert.ok(DENY[k].test(s), k);
});
