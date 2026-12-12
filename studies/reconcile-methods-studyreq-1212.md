# Splitting one venue position into sub-books + drift handling (studyreq, cycle 233)

Study date: 2026-12-12
Row: `t_261212223932036a8f` (seat git1, SL-GOAL studyreq). Slug: `reconcile-methods-studyreq-1212`.
FILES: studies/reconcile-methods-studyreq-1212.md (new; nothing else changed)

Question answered: how do public open-source bots attribute ONE venue/net position to
many internal strategies (sub-books), what do they do when their book and the venue
position drift apart, is a gap ever booked as pnl, and would Bybit hedge mode
(`positionIdx` 1/2) or Bybit sub-accounts remove the netting gap for a many-strategy
single-coin setup. Public code and public docs only; every claim carries file:line or a
doc URL, dated.

## STUDY note (FIRST-GO, before the first edit)

- ASKS: (a) a 3-5 project table {fill -> sub-book assignment, gap behaviour, gap booked
  as pnl?}, each cell file:line or doc URL; (b) a verdict on Bybit hedge mode vs
  sub-accounts with published limits; (c) two ranked adoption methods with cost and one
  risk each; (d) hub-file aggregates or an explicit not-measured. Done when this file
  carries all four, the brief CHECK greps pass (`https://` >= 8 and
  `positionIdx|hedge` >= 3), and `git status` shows only this file added.
- BEST: reuse. No prior fleet study covers sub-book/netting-gap attribution
  (`ls studies/ | grep -iE 'reconcile|drift|position'` on 2026-12-12 returns only
  unrelated slugs: `lander-round-report-reconcile-1210.md`, `seat-score-drift-1210.md`,
  `seem-suite-drift-1210.md`), and the allocated slug is absent, so no stand-down.
  Read the four public repos and the Bybit V5 docs directly rather than re-deriving.
- DATA: measured 2026-12-12 in this worktree at base `a5f860d`. Repo clones read at
  their heads: nautilus_trader `bd3661b46c54428fc329f1e85049813fa2f5c191` (branch
  `develop`, 2026-12-12), hummingbot `3351adad0a09f6a57a202219d3e52fe794672421`
  (branch head 2026-11-18), freqtrade and jesse (heads recorded in Sources). Bybit V5
  doc pages fetched 2026-12-12. Hub file
  `bot/current/data/study-drift-adj-1128.json` is NOT readable from this burst seat:
  `ls` of `bot/` and a repo-wide `find -name 'study-drift-adj*'` return nothing, and
  `ls tools/` holds only `study_freshness_check.py` (no hub reader in this worktree) -
  so (d) is not measured here (the leader computes it separately, per the brief).
- PLAN: (1) table (a) from repo reads; (2) verdict (b) from Bybit V5 docs plus the
  nautilus Bybit adapter's `positionIdx` mapping; (3) ranked (c) with cost + risk;
  (4) explicit not-measured for (d); (5) run the brief CHECK greps and the repo suite.
- DONE-10/10: all four sections present with citations; `grep -cE 'https://'` >= 8;
  `grep -cE 'positionIdx|hedge'` >= 3; `python3 tools/study_freshness_check.py
  studies/reconcile-methods-studyreq-1212.md` exits 0; `python3 -m pytest -q` passes;
  `git status --porcelain` shows only this one path added.

## Scope, distinct neighbours

`studies/lander-round-report-reconcile-1210.md` is landing-gate evidence, not venue
reconciliation; `seat-score-drift-1210.md` and `seem-suite-drift-1210.md` are fleet
instrument drift, not position drift. None of them answers sub-book attribution, so
nothing here re-lands an earlier wave. This file is method evidence for the bot
STUDY-REQ RECONCILE-METHODS row on the hub; it contains no trading-engine or bot code,
no keys, no account ids and no amount figures.

## (a) How each project splits one venue position into sub-books

Table rows below are per project. "sub-book" = an internal object that owns part of one
account-level venue position. "gap" = internal book quantity vs venue-reported quantity
for the same symbol and account.

### nautilus_trader - position ID is the sub-book; reconciliation aligns to the venue

| Question | Answer | Evidence |
|---|---|---|
| How a fill is assigned to a sub-book | By position ID, not by order alone. Under NETTING every strategy fills land in one deterministic position per instrument+strategy: `PositionId::new(format!("{instrument_id}-{strategy_id}"))`. Under HEDGING a new position ID is generated per opening fill, so many sub-books coexist per instrument. | `crates/execution/src/engine/mod.rs:5695-5700` (netting_position_id); `crates/execution/src/engine/mod.rs:4120-4151` (determine_hedging_position_id, generated position ID); docs `docs/concepts/positions.md:21-25,196-222` |
| What happens on a gap between book and venue | A tolerance check first: cached signed qty vs venue qty within one unit of size precision or exactly equal, else it logs "Position discrepancy" and returns false (unresolved). The engine then generates the orders/fills needed to align local state to an authoritative position report, and a startup that cannot align fails closed. | `crates/execution/src/reconciliation/positions.rs:521-556` (check_position_reconciliation); `docs/concepts/execution/reconciliation.md:25-49` (align within tolerances or fail closed); `crates/execution/src/reconciliation/positions.rs:49` (DEFAULT_TOLERANCE 0.0001 = 0.01% on the average price, stated in `crates/execution/src/reconciliation/mod.rs:16-41`) |
| Is a gap ever booked as pnl? | No. Synthetic fills use reported or calculated prices and "do not reconstruct missing historical PnL"; the stated invariant over all generated fills is that they "preserve correct unrealized PnL". | `docs/concepts/execution/reconciliation.md:499-501`; `crates/execution/src/reconciliation/mod.rs:33-40` (invariants 3 and 4: correct unrealized PnL, deterministic synthetic ids so restart replays dedupe) |

The netting gap is named explicitly in the docs: "Multiple strategies can hold cached
positions for the same account and instrument, but venues report a single account-level
net position. Prefer one claiming strategy per NETTING account/instrument pair when
resuming external state" (`docs/concepts/execution/reconciliation.md:453-457`). The
strategy-vs-venue OMS matrix states the same thing as a table row: a `HEDGING` strategy
against a `NETTING` venue yields "Multiple virtual positions against the venue's single
net position", and a `NETTING` strategy on a `HEDGING` venue yields "One virtual
position across the venue positions"
(`docs/concepts/positions.md:226-240`). Order submission is guarded the same way: a
`positionId` that does not match the expected NETTING id is denied unless the strategy is
HEDGING (`crates/execution/src/engine/mod.rs:3850-3905`), and for EXTERNAL (venue-side)
fills the engine warns "Cannot route automatic EXTERNAL NETTING fill ... " when no
recovered netting position exists
(`crates/execution/src/engine/mod.rs:4192-4245`).

### hummingbot - executors own fills; controllers net their own executors into a PositionHold; the venue is never read

| Question | Answer | Evidence |
|---|---|---|
| How a fill is assigned to a sub-book | By client-order-id match inside each executor. A fill event reaches every executor listening on the connector, and `process_order_filled_event` books it only into `_open_order`/`_close_order`/`_take_profit_limit_order` whose `order_id` equals the event's, via `update_tracked_orders_with_order_id`. | `hummingbot/strategy_v2/executors/position_executor/position_executor.py:664-670` (event handler ignores the market/account); `:641-655` (order-id match) |
| What happens on a gap between book and venue | Nothing is read from the venue to detect it. The executor's position is reconstructed from its own fills: `amount_to_close = self.open_filled_amount - self.close_filled_amount`, `filled_amount = open + close`, and `entry_price` is the executed-price average of the open order. Start-up seeding comes from controller config `initial_positions` or DB rows, never from the venue account, and no view reports venue positions. | `hummingbot/strategy_v2/executors/position_executor/position_executor.py:100-141,170-188` (internal book); `hummingbot/strategy/strategy_v2_base.py:647-651` + `hummingbot/strategy_v2/controllers/market_making_controller_base.py:376-391` (`apply_initial_setting` is `pass`; `get_current_base_position` sums `self.positions_held` only); `hummingbot/strategy_v2/controllers/controller_base.py:80-86` (config seed) |
| Is a gap ever booked as pnl? | No gap is booked, because no gap is ever measured. Realized pnl comes only from the bot's own fills, in two places: the executor's own close math and the controller-level `PositionHold._process_order`, which nets opposite-side fills of one controller on one (connector, pair) and books realized pnl for the matched portion. Grep for `gap/drift/mismatch/residual/sync_position` over `strategy_v2` returns nothing position-related. | `hummingbot/strategy_v2/executors/position_executor/position_executor.py:243-257` (realized pnl from own fills); `hummingbot/strategy_v2/executors/executor_orchestrator.py:107-169,76-78` (per-controller netting with realized-pnl booking); `hummingbot/strategy_v2/executors/executor_orchestrator.py:36-51` (`PositionHold`: `net_amount_base`, `avg_entry_price`, `realized_pnl_quote`) |

The sub-book is keyed at two levels: per executor (its own orders) and per controller
(`executor_orchestrator.py:234,474`, `positions_held` per `controller_id`), where a hold
matches on `position.trading_pair == executor_info.trading_pair and
position.connector_name == executor_info.connector_name`, with the side only
distinguished in perpetual HEDGE mode
(`hummingbot/strategy_v2/executors/executor_orchestrator.py:681-699`, `:654-679`).
Two controllers on the same connector+pair keep separate PositionHolds, and nothing
aggregates them or reconciles them against the venue. The netting is deliberately
delegated to the venue, and the docstring names the failure mode this study is about: in
one-way perpetuals "the account holds a single netted position, so tagging the close as
`PositionAction.CLOSE` - which Binance and Hyperliquid translate into a reduce-only order
- is both unnecessary and harmful: opposite-side level executors net against the shared
position and their genuine reducing / round-trip orders get rejected", so the close is
sent as `PositionAction.OPEN`, which carries no reduce-only flag, and only HEDGE mode
keeps `PositionAction.CLOSE`
(`hummingbot/strategy_v2/executors/position_executor/position_executor.py:207-225`). The
close quantity is still `amount_to_close` from internal state (`:492-501`), so if the
venue net drifted (manual trade, foreign bot, missed fill) the bot closes the wrong
size, and with `OPEN` it can grow or flip the venue position with nothing flagging it.
`net_position` and `position_report` have 0 matches repo-wide; no `strategy_v2` view
reads `market.account_positions`.

### freqtrade - one Trade sub-book per pair; own order list is authoritative

| Question | Answer | Evidence |
|---|---|---|
| How a fill is assigned to a sub-book | A `Trade` is the sub-book, and its order list is matched by order id. `update_trade(order)` books a venue fill into that trade only: `self.open_rate = order.safe_price`, `self.amount = order.safe_amount_after_fee`, and exit orders drive `self.close(order.safe_price)` when the filled amount covers the position. | `freqtrade/persistence/trade_model.py:883-934` (update_trade); `freqtrade/freqtradebot.py:2495-2545` (update_trade_state: fetch by order id -> `trade.update_order` -> `trade.update_trade`); `freqtrade/freqtradebot.py:660-682` (re-finding a lost order walks the trade's own stored orders) |
| What happens on a gap between book and venue | Nothing is aligned to the venue, because only one sub-book per pair exists by design: "Can freqtrade open multiple positions on the same pair in parallel? No. Freqtrade will only open one position per pair at a time." The bot's own order list is the authority: quantities, stake and averages are recomputed from `self.orders` in `recalc_trade_from_orders`. The venue position is read for exactly one field - the liquidation price - and never for size. | `docs/faq.md:25-29` (one position per pair; `adjust_trade_position()` is the documented adjustment path); `freqtrade/persistence/trade_model.py:1239-1300` (recalc from own orders); `freqtrade/exchange/exchange.py:1955-1958` (fetch_positions) and `:4282-4297` (only `pos["liquidationPrice"]` is used) |
| Is a gap ever booked as pnl? | No. Profit is computed from the bot's own fills and the rate passed in: `calculate_profit` builds close and open trade values from `self.open_rate`/`self.close_rate` plus funding fees, and realized profit accumulates only from the trade's own exit orders inside `recalc_trade_from_orders` (`close_profit_abs`, `realized_profit`). A venue-side position the bot does not own never enters any of these three. | `freqtrade/persistence/trade_model.py:1131-1180` (calculate_profit); `:1239-1300` (close_profit_abs / realized_profit from own orders only) |

Consequence for a many-strategy single-coin setup: a freqtrade deployment gets one
sub-book per pair per bot instance, so N strategies on one coin means N bot processes
(or N accounts) with the venue netting each one, not N sub-books inside one book. There
is no code path that attributes a venue fill the bot did not place, and no code path
that reconciles `sum(trade amounts)` against the venue position.

### jesse - one Position per (exchange, symbol) for the whole session

| Question | Answer | Evidence |
|---|---|---|
| How a fill is assigned to a sub-book | There is one sub-book per exchange-symbol pair, not per strategy: positions live in `store.positions.storage` keyed `f'{exchange}-{symbol}'`, created for every exchange and symbol in the config at startup, and read back by `get_position(exchange, symbol)`. Fills mutate that single Position's qty and entry price (open / increase / reduce / close). | `jesse/services/position_service.py:14-21` (initialize_positions_state: `key: str = f'{exchange}-{symbol}'`); `jesse/services/position_service.py:23-31` (create_position); `jesse/store/state_positions.py` (`storage` and `get_position(exchange, symbol)`); `jesse/services/position_service.py:67-124` (increase/reduce/open mutate qty and entry price) |
| What happens on a gap between book and venue | The venue quantity wins, but a live driver has to push it in: jesse core never fetches positions, while `update_from_stream` accepts a venue data dict and overwrites local qty with the venue qty on any difference, re-seeds entry/liquidation price for margin accounts, and restores the persisted open trade on the first pass. Grep `fetch_positions` / `fetchPosition` / `private_get_position` / `position_idx` over `jesse/` at head `58ff14ff58ba691b0733601f26a9b0e1f4f0e7d8` = 0 hits (measured 2026-12-12); exchange balance/fee/leverage are seeded from config, not the venue. | `jesse/services/position_service.py:219` (`update_from_stream(position, data, is_initial, open_trade, p_orders)`); `:235-237` (`if position.qty != data['qty']: position.qty = data['qty']`); `:225-229` (margin entry/liquidation price taken from `data`); `:250` (`restore_open_trade` caller, `is_initial` only); `jesse/services/closed_trade_service.py:100-113` (`restore_open_trade`) with `:102` "Hydrate once so repeat reconciliation cannot duplicate fills or their fees."; `jesse/services/exchange_service.py:9-24` (`starting_assets` from `config`) |
| Is a gap ever booked as pnl? | No. Position pnl is derived from the position's own entry price and size against the current or mark price (`pnl` returns `value - abs(entry_price * qty)`), realized pnl is added to the exchange balance only from the position's own close fill, and the gap path refuses rather than books: `close_trade` returns early when the trade is not open. | `jesse/models/Position.py:155-168` (pnl from own entry_price and qty); `jesse/services/position_service.py:29-44,64-75` (realized pnl from the position's own close price); `jesse/services/closed_trade_service.py:116-124` (`close_trade`: `if not t.is_open:` -> logs "Unable to close a trade ... unstable connection to the exchange" -> `return`, booking nothing) |

Consequence for a many-strategy single-coin setup: all strategies in one jesse session
share one Position per (exchange, symbol), so a second strategy's fills net into the
same internal book as the first - the opposite of a sub-book, and drift is settled by
replacing the local quantity with the venue quantity rather than by attributing fills.
Splitting by coin then requires separate sessions/processes (or separate accounts), one
per strategy.

## (b) Would Bybit hedge mode (`positionIdx` 1/2) or sub-accounts remove the netting gap?

### hedge mode: two venue buckets per symbol per account, not N

Bybit V5 defines `positionIdx` as the position index used in different position modes:
`0` one-way mode position, `1` Buy side of hedge-mode position, `2` Sell side of
hedge-mode position (https://bybit-exchange.github.io/docs/v5/enum). The position list
endpoint returns the same field on every position and labels it `0`: One-Way Mode, `1`:
Buy side of both side mode, `2`: Sell side of both side mode
(https://bybit-exchange.github.io/docs/v5/position). `positionIdx` is **required** on an
order under hedge mode (https://bybit-exchange.github.io/docs/v5/order/create-order).
Switch Position Mode sets `mode` `0` = Merged Single and `3` = Both Sides, only for
USDT perpetual and Inverse futures, with priority symbol > coin > system default and the
system default being one-way; when switched by coin, only symbols without positions and
orders are switched
(https://bybit-exchange.github.io/docs/v5/position/position-mode).

So a single UID in hedge mode gives at most TWO venue-side positions per symbol (buy
side, sell side). That removes only the buy/sell netting gap; it cannot give N
strategies N distinct venue positions on one account. The mapping is one-to-one with the
implementations read here: the nautilus Bybit adapter derives the venue position id from
the index alone - `make_venue_position_id` maps `0`->`ONEWAY`, `1`->`LONG`, `2`->`SHORT`
into `PositionId::new(format!("{instrument_id}-{side}"))`, and
`make_hedge_venue_position_id` returns an id for index `1|2` only - so the index
collides by construction for any strategy beyond the two sides
(`crates/adapters/bybit/src/common/parse.rs:1095-1116`). The adapter also resolves which
index to send from the configured per-symbol position mode plus order side and
reduce-only, with a manual override always winning
(`crates/adapters/bybit/src/config.rs:357` for the `position_mode`
map keyed by symbol string; `crates/adapters/bybit/src/common/enums.rs:110-115` for the
two modes `MergedSingle = 0` / `BothSides = 3`, matching the switch-mode `mode` values;
`crates/adapters/bybit/src/execution.rs:824-845` for the resolution, and
`crates/adapters/bybit/src/execution.rs:925-933` for applying the configured mode by
calling switch-mode per symbol at startup).

Verdict on hedge mode: it closes the long/short netting gap on one coin (the two sides
stop offsetting each other into one net), which is what the sub-book ledger needs when
strategies disagree on direction. It does not scale past two sub-books per symbol per
account, and it costs margin: "HEDGING can increase margin requirements when a venue
maintains long and short positions independently"
(`docs/concepts/positions.md:226-230`, nautilus repo). A `HEDGING` strategy on a
`NETTING` venue is still the "multiple virtual positions against the venue's single net
position" case
(`docs/concepts/positions.md:237-240`).

The venue-side attribution hooks are the same in either mode, and they are what a
sub-book ledger can key on: `orderLinkId` is user-customised, max 36 characters and must
be unique, and Bybit "can link this ID to the order ID in the system"
(https://bybit-exchange.github.io/docs/v5/order/create-order). Every execution record
returns that `orderLinkId` next to `orderId`, `execId`, `execPrice`, `execQty`,
`closedSize` and `seq`, where `seq` is the "cross sequence, used to associate each fill
and each position update", and the query priority is orderId > orderLinkId > symbol >
baseCoin (https://bybit-exchange.github.io/docs/v5/order/execution). That is enough to
attribute a venue fill to a sub-book (by its `orderLinkId` tag) and to detect drift
(compare the sum of attributed `execQty` per symbol against the venue position `size`,
using `seq` to order the two).

### sub-accounts: one net position per UID, so N strategies can each own one

A Bybit position is per symbol per account, and a sub UID is its own account: the
master key creates it with `POST /v5/user/create-sub-member` (username 6-16 chars,
letters+digits, `memberType` `1` normal subaccount or `6` custodial), and a separate key
is created per sub UID with `POST /v5/user/create-sub-api`, which takes `subuid` plus
permissions such as `ContractTrade: ["Order","Position"]`, and notes a key with no IP
binding is invalid after 90 days
(https://bybit-exchange.github.io/docs/v5/user/create-subuid,
https://bybit-exchange.github.io/docs/v5/user/create-subuid-apikey). Published limits
that matter:

| Limit (published) | Value | Source |
|---|---|---|
| Sub-account count per master | No per-master cap is published on the pages read. The only published sub-account cardinalities are the listing endpoints: at most 1,000 sub UIDs from the limited endpoint, and an unlimited endpoint that exists for "the client who has over 10k sub accounts" | https://bybit-exchange.github.io/docs/v5/user/subuid-list, https://bybit-exchange.github.io/docs/v5/user/page-subuid |
| API rate per UID | "The API rate limit is based on the rolling time window per second and UID" - so the budget is per UID, and each sub-account gets its own. Published per-UID values read: `/v5/order/create` 10/s (linear), `/v5/position/list` 50/s, `/v5/execution/list` 50/s, `/v5/order/realtime` 50/s | https://bybit-exchange.github.io/docs/v5/rate-limit |
| IP limit (shared, not per UID) | 600 requests per 5-second window per IP, across all traffic to the API hosts; over it returns "403, access too frequent" | https://bybit-exchange.github.io/docs/v5/rate-limit |
| Sub-account admin endpoints | `create-sub-member` 1 req/s, `create-sub-api` 1 req/s, `query-sub-members` 10 req/s, `inter-transfer` 60 req/min, `universal-transfer` 5 req/s | https://bybit-exchange.github.io/docs/v5/rate-limit |
| Orders per symbol per account | 500 active orders per symbol (perps & futures), 10 active conditional orders per symbol | https://bybit-exchange.github.io/docs/v5/order/create-order |
| Risk control across master+subs | Bybit monitors API requests and reserves the right to restrict when "the total number of orders of a single user (aggregated the number of orders across main account and subaccounts) within a day (UTC 0 - UTC 24) exceeds a certain upper limit" | https://bybit-exchange.github.io/docs/v5/order/create-order |
| Moving a position between UIDs | `POST /v5/position/move-positions`, master key only, master-sub or sub-sub UIDs, up to 25 legs per request, price within 5% of mark, no trading fee, and `fromUid`/`toUid` must both be UTA and "need to be one-way mode when moving the positions" | https://bybit-exchange.github.io/docs/v5/position/move-position |

Verdict on sub-accounts: yes, this removes the netting gap for a many-strategy single
coin, because each strategy (or strategy family) trades its own net position on its own
UID and the venue no longer nets across strategies. The cost is the published limits
above: the venue-side netting gap is replaced by an ops surface of one UID + one key per
sub-book, the shared per-IP 600/5s ceiling that all sub-accounts still hit from one
host, the aggregated daily order-count risk control, and the fact that repositioning a
position between UIDs requires one-way mode on both legs.

One venue-level drift rule applies to either choice, from Bybit's own FAQ: rely on the
websocket for latest and complete data, then "query the REST API to fill in any
discrepancies in data - or between websocket disconnections", and "save all of this data
locally" because that "frees up your rate limits" and gives redundancy
(https://bybit-exchange.github.io/docs/faq). The same page warns that closed-pnl
`entryPrice`/`exitPrice` are not the actual execution prices of the orders
(https://bybit-exchange.github.io/docs/faq) - a gap between a book's own pnl and the
venue's reported closed pnl is a reporting artefact of the venue, not a pnl to book.

## (c) Ranked methods to adopt

1. **Per-strategy sub-book ledger reconciled to the venue net position, with the
   difference held in an explicit unattributed bucket that is never strategy pnl.**
   Do this first. Mechanism copied from the strongest public pattern read here: the
   sub-book is keyed (exchange, symbol, strategy) and a fill is attributed by the
   strategy's own order id (nautilus by position id: `crates/execution/src/engine/mod.rs:5695-5700`;
   `docs/concepts/positions.md:21-25`), and the ledger is reconciled against the venue
   position report on a clock and at startup, with generated correction events at the
   venue price so unrealised pnl stays correct and no historical pnl is invented
   (`docs/concepts/execution/reconciliation.md:499-501`;
   `crates/execution/src/reconciliation/mod.rs:33-40`). Venue drift is then closed by
   alignment, not by booking: `check_position_reconciliation` compares cached vs venue
   signed quantity within one unit of size precision and only logs and refuses when
   outside tolerance (`crates/execution/src/reconciliation/positions.rs:521-556`).
   Cost in code: one attribution table keyed (exchange, symbol, strategy, order_id); one
   periodic venue-position fetch per symbol; one synthetic-fill generator with
   deterministic ids; one tolerance constant; one alarm when the tolerance check fails.
   Risk: two-sided attribution is ambiguous when two strategies hold opposite positions
   in the same symbol and the venue only reports the net - the public answer is to force
   one claiming strategy per (account, instrument) net position
   (`docs/concepts/execution/reconciliation.md:453-457`), so a mis-assigned fill in a
   crowded net position can still be attributed to the wrong sub-book until the next
   reconciliation, and the correction event's own price is the venue's average, not the
   strategy's fills.

2. **Venue-side separation: one sub-UID per sub-book on the same coin, orderLinkId
   carrying the strategy inside the UID.** Second, and only for sub-books that must own
   real venue positions. This is the only option in (b) that removes the netting gap
   itself, because the venue nets per UID. `orderLinkId` is the venue's own per-order
   hook: user-customised, max 36 characters, unique, and Bybit links it to the system
   order id (https://bybit-exchange.github.io/docs/v5/order/create-order). Cost in code:
   a UID/key registry, per-UID order creation and position fetching, a transfer path to
   move margin between UIDs, and one extra websocket + REST session per UID with its own
   rate accounting. Risk: the published limits bind here rather than in code - one shared
   per-IP 600/5s ceiling for every UID on one host, per-UID order/list rates of 10/s and
   50/s, the aggregated main+sub daily order count
   (https://bybit-exchange.github.io/docs/v5/rate-limit,
   https://bybit-exchange.github.io/docs/v5/order/create-order), and any repositioning
   between UIDs needs one-way mode on both legs
   (https://bybit-exchange.github.io/docs/v5/position/move-position).

Why this order: method 1 is a pure software change measured on one host, works on every
venue, and never invents pnl; method 2 buys true venue-side ownership but spends the
published sub-account limits and an ops surface, so it is worth it only for sub-books
whose pnl attribution must be venue-provable (a sub-book that must report its own
closed pnl) rather than internally reconciled.

## (d) Hub aggregates (optional): not measured

not measured: hub file unreachable from burst seat. `bot/` does not exist in this
worktree and a repo-wide `find -name 'study-drift-adj*'` (2026-12-12, base `a5f860d`)
returns nothing; `ls tools/` holds only `study_freshness_check.py`, so no hub reader is
available from this seat to read `bot/current/data/study-drift-adj-1128.json`. No raw or
aggregate row data from that file is copied into this repo. The leader computes the top 5
tags and top 5 days by |DRIFT_ADJ| separately, per the brief.

## Limits of what was measured

- Only four public projects were read (nautilus_trader, hummingbot, freqtrade, jesse)
  against the Bybit V5 docs. freqtrade and jesse were read at their repository heads as
  recorded in Sources; any behaviour added after those heads is not covered.
- Bybit sub-account counts are quoted as published (1,000 on the limited list endpoint;
  an unlimited endpoint for clients with over 10k sub accounts). No per-master cap number
  is published on the pages read, so none is invented here. VIP/PRO rate-limit uplift
  pages (https://bybit-exchange.github.io/docs/v5/rate-limit/rules-for-vips) were not
  read this cycle.
- No live venue calls were made from this seat; all venue claims are doc claims dated
  2026-12-12, and all code claims are file:line in the public repository heads listed in
  Sources.
- Hedge-mode margin cost is quoted from the nautilus repo's own warning, not measured on
  a Bybit account.

## Sources

- Code (repo state read 2026-12-12): nautilus_trader, branch `develop`, head commit
  `bd3661b46c54428fc329f1e85049813fa2f5c191`, files under `crates/execution/src/` and
  `crates/adapters/bybit/src/`, plus `docs/concepts/positions.md` and
  `docs/concepts/execution/reconciliation.md`.
- Code (repo state read 2026-12-12): hummingbot, head commit
  `3351adad0a09f6a57a202219d3e52fe794672421`, files under `hummingbot/strategy_v2/`.
- Code (repo state read 2026-12-12): freqtrade, branch `develop`, head commit
  `a6456ff8d9a8c8662f96853a27bdfd5025cdb63b` (2026-12-12), files under `freqtrade/` and
  `docs/`.
- Code (repo state read 2026-12-12): jesse, branch `master`, head commit
  `58ff14ff58ba691b0733601f26a9b0e1f4f0e7d8`, files under `jesse/`.
- Platform (docs fetched 2026-12-12): Bybit V5 API docs - position/list
  (https://bybit-exchange.github.io/docs/v5/position), positionIdx enum
  (https://bybit-exchange.github.io/docs/v5/enum), create order
  (https://bybit-exchange.github.io/docs/v5/order/create-order), switch position mode
  (https://bybit-exchange.github.io/docs/v5/position/position-mode), rate limit rules
  (https://bybit-exchange.github.io/docs/v5/rate-limit), move position
  (https://bybit-exchange.github.io/docs/v5/position/move-position), create sub UID
  (https://bybit-exchange.github.io/docs/v5/user/create-subuid), create sub UID API key
  (https://bybit-exchange.github.io/docs/v5/user/create-subuid-apikey), sub UID list
  limited (https://bybit-exchange.github.io/docs/v5/user/subuid-list), sub UID list
  unlimited (https://bybit-exchange.github.io/docs/v5/user/page-subuid), FAQ
  (https://bybit-exchange.github.io/docs/faq).

## Check line

CHECK (brief): `grep -cE 'https://' studies/reconcile-methods-studyreq-1212.md` (target
>= 8) and `grep -cE 'positionIdx|hedge' studies/reconcile-methods-studyreq-1212.md`
(target >= 3), then `python3 tools/study_freshness_check.py
studies/reconcile-methods-studyreq-1212.md` (exit 0), then `python3 -m pytest -q`
(passes), then `git status --porcelain` shows only this file added.