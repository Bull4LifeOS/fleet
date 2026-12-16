// Server-side loading and rendering of Hud.svelte (row W-world-hud t_261215234702929d9e).
//
// The Suite ports Hud.svelte by copy (Vite compiles it there); here, in plain Node, the test and the
// bench compile it with svelte/compiler (generate:'server', css:'injected' so the panel styles land in
// render().head) and render with svelte/server render(). The compiled module imports the bare specifier
// 'svelte/internal/server', so it is written to a uniquely named temp .mjs BESIDE Hud.svelte (inside the
// package tree, where 'svelte' and the component's relative imports format.js / contract.js resolve) and
// removed again as soon as it is imported — a data: URL cannot resolve bare specifiers in Node.
import { readFileSync, writeFileSync, rmSync } from 'node:fs';
import { compile } from 'svelte/compiler';
import { render } from 'svelte/server';

const HUD_SOURCE_URL = new URL('./Hud.svelte', import.meta.url);
let loadCounter = 0;

/**
 * Compile Hud.svelte for server rendering.
 * @returns {{jsCode: string, cssCode: string|null, warnings: {code: string, message: string}[], runes: boolean}}
 *   warnings normalized to {code, message}; runes is the compiler's runes-mode metadata.
 */
export function compileHudSource() {
  const source = readFileSync(HUD_SOURCE_URL, 'utf8');
  const out = compile(source, { generate: 'server', filename: 'Hud.svelte', css: 'injected' });
  return {
    jsCode: out.js.code,
    cssCode: out.css ? out.css.code : null,
    warnings: (out.warnings ?? []).map((w) => ({ code: w.code, message: w.message })),
    runes: out.metadata?.runes === true,
  };
}

/**
 * Compile Hud.svelte once and import the compiled server component. The result is cached for the
 * process: Node caches modules by URL, and the component source does not change under a running test.
 * @returns {Promise<{component: Function, warnings: {code: string, message: string}[], runes: boolean}>}
 */
let cachedLoad = null;
export function loadHudComponent() {
  cachedLoad ??= (async () => {
    const compiled = compileHudSource();
    loadCounter += 1;
    const tmp = new URL(`.hud-compiled-${process.pid}-${loadCounter}.mjs`, import.meta.url);
    writeFileSync(tmp, compiled.jsCode);
    try {
      const mod = await import(tmp.href);
      return { component: mod.default, warnings: compiled.warnings, runes: compiled.runes };
    } finally {
      rmSync(tmp, { force: true });
    }
  })();
  return cachedLoad;
}

/**
 * Render one region's HUD panel to HTML on the server.
 * @param {object} snapshot a contract snapshot (src/feed/contract.js)
 * @param {string} regionId a region id present in snapshot.regions ('R1'..'R10')
 * @param {string|number|Date} [nowIso] reference clock for source ages (default: snapshot.at)
 * @returns {Promise<{body: string, head: string, warnings: {code: string, message: string}[]}>}
 * @throws {RangeError} when regionId names no region of the snapshot
 */
export async function renderHudRegion(snapshot, regionId, nowIso) {
  const regions = snapshot?.regions ?? [];
  if (!regions.some((r) => r.id === regionId)) {
    throw new RangeError(`unknown region id: ${regionId}`);
  }
  const { component, warnings } = await loadHudComponent();
  const result = await render(component, { props: { snapshot, regionId, nowIso: nowIso ?? snapshot?.at ?? null } });
  return { body: result.body, head: result.head, warnings };
}

/**
 * Render the HUD panel for every region of a snapshot, in snapshot region order.
 * @param {object} snapshot a contract snapshot
 * @param {string|number|Date} [nowIso] reference clock for source ages (default: snapshot.at)
 * @returns {Promise<{regionId: string, body: string, head: string}[]>}
 */
export async function renderAllHudRegions(snapshot, nowIso) {
  const out = [];
  for (const region of snapshot?.regions ?? []) {
    const { body, head } = await renderHudRegion(snapshot, region.id, nowIso);
    out.push({ regionId: region.id, body, head });
  }
  return out;
}
