<script>
  // Region HUD panel (row W-world-hud t_261215234702929d9e): the panel a region shows when selected —
  // its units (alive, model, rating, power), its fires, its quests (counts, sitting), its meters and,
  // for R7, its machines. EVERY number is rendered in a line that also carries its source and age
  // ([src <name>, <age> old] from snapshot.sources, via format.js) — the world shows only real data,
  // each number with its source and its age (world_lab/README.md). Fires come from the engine's own
  // firesFrom (contract.js: "a piece may show fires better, never find fewer"); a region with no fire
  // renders no fire line at all. "Sitting" is not a contract field: the panel labels the two stored
  // sitting states as themselves — units alive:'waiting' and quests status:'todo'.
  import { firesFrom } from '../../src/feed/contract.js';
  import { ageLabel, sourceOf, meterLine, machineLine, questLine } from './format.js';

  let { snapshot, regionId, nowIso = snapshot?.at ?? null } = $props();

  const region = $derived(
    (snapshot?.regions ?? []).find((r) => r.id === regionId) ?? { id: regionId, key: '', name: 'Unknown region' },
  );
  const units = $derived((snapshot?.units ?? []).filter((u) => u.region === regionId));
  const meters = $derived((snapshot?.meters ?? []).filter((m) => m.region === regionId));
  const quests = $derived((snapshot?.quests ?? []).filter((q) => q.region === regionId));
  const machines = $derived((snapshot?.machines ?? []).filter((m) => m.region === regionId));
  const fires = $derived(firesOf(snapshot, regionId));

  const workingCount = $derived(units.filter((u) => u.alive === 'working').length);
  const waitingCount = $derived(units.filter((u) => u.alive === 'waiting').length);
  const stoppedCount = $derived(units.filter((u) => u.alive === 'stopped').length);
  const todoCount = $derived(quests.filter((q) => q.status === 'todo').length);
  const claimedCount = $derived(quests.filter((q) => q.status === 'claimed').length);
  const blockedCount = $derived(quests.filter((q) => q.status === 'blocked').length);
  const doneCount = $derived(quests.filter((q) => q.status === 'done').length);
  const voidCount = $derived(quests.filter((q) => q.status === 'void').length);
  const redCount = $derived(meters.filter((m) => m.level === 'RED').length);
  const amberCount = $derived(meters.filter((m) => m.level === 'AMBER').length);
  const greenCount = $derived(meters.filter((m) => m.level === 'GREEN').length);

  // The fires of one region by the reference rule; a snapshot missing a collection contributes none.
  function firesOf(snap, id) {
    const safe = {
      meters: snap?.meters ?? [],
      units: snap?.units ?? [],
      machines: snap?.machines ?? [],
      quests: snap?.quests ?? [],
    };
    return firesFrom(safe).filter((f) => f.region === id);
  }

  // '[src <name>, <age> old]' for the collection that fed a record (format.js sourceOf/ageLabel).
  function srcTail(collection) {
    const src = sourceOf(snapshot, collection);
    return `[src ${src.name}, ${ageLabel(src.at, nowIso)} old]`;
  }

  // A fire count is derived from every collection, so its tail names all four contributing sources.
  const firesTail = $derived(
    `[src ${['meters', 'units', 'machines', 'quests']
      .map((c) => {
        const s = sourceOf(snapshot, c);
        return `${s.name}, ${ageLabel(s.at, nowIso)} old`;
      })
      .join('; ')}]`,
  );

  const FIRE_COLLECTION = { meter: 'meters', unit: 'units', machine: 'machines', quest: 'quests' };
  function fireSrcTail(fire) {
    return srcTail(FIRE_COLLECTION[fire.source] ?? 'meters');
  }

  // Power is the contract's full_power (boolean|null): true/false are facts, null never becomes a guess.
  function powerLabel(u) {
    if (u.full_power === true) return 'full power';
    if (u.full_power === false) return 'not full power';
    return 'power unknown';
  }
</script>

<section class="hud" data-region={regionId}>
  <header class="hud-head">
    <h2 class="hud-title">{region.name}</h2>
    <p class="sub">{region.key}</p>
  </header>

  <div class="stats">
    <p class="stat">Units {units.length} <span class="src">{srcTail('units')}</span></p>
    <p class="stat">Working {workingCount} <span class="src">{srcTail('units')}</span></p>
    <p class="stat">Sitting (waiting) {waitingCount} <span class="src">{srcTail('units')}</span></p>
    <p class="stat">Stopped {stoppedCount} <span class="src">{srcTail('units')}</span></p>
    <p class="stat">Quests {quests.length} <span class="src">{srcTail('quests')}</span></p>
    <p class="stat">Quests sitting (todo) {todoCount} <span class="src">{srcTail('quests')}</span></p>
    <p class="stat">Quests claimed {claimedCount} <span class="src">{srcTail('quests')}</span></p>
    <p class="stat">Quests blocked {blockedCount} <span class="src">{srcTail('quests')}</span></p>
    <p class="stat">Quests done {doneCount} <span class="src">{srcTail('quests')}</span></p>
    <p class="stat">Quests void {voidCount} <span class="src">{srcTail('quests')}</span></p>
    <p class="stat">Meters {meters.length} <span class="src">{srcTail('meters')}</span></p>
    <p class="stat">Meters RED {redCount} <span class="src">{srcTail('meters')}</span></p>
    <p class="stat">Meters AMBER {amberCount} <span class="src">{srcTail('meters')}</span></p>
    <p class="stat">Meters GREEN {greenCount} <span class="src">{srcTail('meters')}</span></p>
    <p class="stat">Machines {machines.length} <span class="src">{srcTail('machines')}</span></p>
    <p class="stat">Fires {fires.length} <span class="src">{firesTail}</span></p>
  </div>

  <div class="panels">
    <div class="panel">
      <h3 class="panel-title">Units</h3>
      {#if units.length > 0}
        <ul class="list">
          {#each units as u (u.id)}
            <li data-unit={u.id}>
              <span class="id">{u.id}</span> <span class="alive">{u.alive}</span>
              <span class="model">{u.model}</span> <span>rating {u.rating ?? '-'}</span>
              <span>{powerLabel(u)}</span> <span class="src">{srcTail('units')}</span>
            </li>
          {/each}
        </ul>
      {/if}
    </div>

    <div class="panel">
      <h3 class="panel-title">Fires</h3>
      {#if fires.length > 0}
        <ul class="list">
          {#each fires as f (f.id)}
            <li data-fire={f.id}>
              <span class="id">{f.level} {f.ref} {f.source}</span> <span>{f.why}</span>
              <span class="src">{fireSrcTail(f)}</span>
            </li>
          {/each}
        </ul>
      {/if}
    </div>

    <div class="panel">
      <h3 class="panel-title">Quests</h3>
      {#if quests.length > 0}
        <ul class="list">
          {#each quests as q (q.id)}
            <li data-quest={q.id}>
              <span>{questLine(snapshot, q.id, nowIso)}</span>
              <span class="src">{srcTail('quests')}</span>
            </li>
          {/each}
        </ul>
      {/if}
    </div>

    <div class="panel">
      <h3 class="panel-title">Meters</h3>
      {#if meters.length > 0}
        <ul class="list">
          {#each meters as m (m.id)}
            <li data-meter={m.id}><span>{meterLine(snapshot, m.id, nowIso)}</span></li>
          {/each}
        </ul>
      {/if}
    </div>

    {#if machines.length > 0}
      <div class="panel">
        <h3 class="panel-title">Machines</h3>
        <ul class="list">
          {#each machines as m (m.id)}
            <li data-machine={m.id}><span>{machineLine(snapshot, m.id, nowIso)}</span></li>
          {/each}
        </ul>
      </div>
    {/if}
  </div>
</section>

<style>
  /* Scoped panel styles, no CSS framework: a wide grid of stat chips and panels whose lists scroll
     internally, so the whole panel stays readable inside a 1707x960 viewport (the admin's screen). */
  .hud {
    box-sizing: border-box;
    width: 100%;
    max-width: 1680px;
    margin: 0 auto;
    padding: 18px 22px;
    background: #10151c;
    color: #e8eef4;
    font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;
    font-size: 16px;
    line-height: 1.45;
  }
  .hud-head {
    display: flex;
    align-items: baseline;
    gap: 12px;
  }
  .hud-title {
    margin: 0;
    font-size: 26px;
  }
  .sub {
    margin: 0;
    color: #8fb3d9;
  }
  .stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 8px;
    margin: 14px 0 18px;
  }
  .stat {
    margin: 0;
    padding: 8px 10px;
    background: #171e28;
    border: 1px solid #263142;
    border-radius: 6px;
  }
  .panels {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(420px, 1fr));
    gap: 16px;
    align-items: start;
  }
  .panel {
    background: #121922;
    border: 1px solid #263142;
    border-radius: 8px;
    padding: 12px 14px;
  }
  .panel-title {
    margin: 0 0 6px;
    font-size: 18px;
  }
  .list {
    list-style: none;
    margin: 8px 0 0;
    padding: 0;
    max-height: 340px;
    overflow: auto;
  }
  .list li {
    padding: 6px 4px;
    border-bottom: 1px solid #1e2936;
    overflow-wrap: anywhere;
  }
  .id {
    font-weight: 650;
  }
  .alive {
    color: #e8eef4;
  }
  .model {
    color: #c9d6e3;
  }
  .src {
    color: #8fb3d9;
    font-size: 0.85em;
  }
</style>
