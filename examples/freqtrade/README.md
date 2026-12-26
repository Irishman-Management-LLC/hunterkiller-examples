# Freqtrade wall example

Docs of the data: https://hunterkiller.io/for-agents

```sh
curl --fail-with-body --max-time 20 https://hunterkiller.io/api/v1/levels/BTCUSDT
```

No key is needed. BTC, like the other five free coins, is 2 hours behind. For live
walls supply a Bot API key, or a free key with prepaid credits: then every call
spends one credit. [Prices and terms](../../README.md#live-data-and-what-it-costs).
A 401 is a failure, not data.

`HunterKillerWalls.py` is a Freqtrade 2026.10 paper only strategy. It uses the
API's nearest lower wall as a stop and upper wall as a target. It requires a
price inside that pair and at least as much room to the target as to the stop.
The pair stays fixed for an open position. No parameter search was performed.
An unavailable feed cannot create a new position. Historical mode requires a
receipt file and never fetches today's walls.

From this repository root:

```sh
python -m pip install ./packages/langchain
cp examples/freqtrade/HunterKillerWalls.py strategies/hk_strategy_core.py user_data/strategies/
```

Keep `dry_run: true`, a static `BTC/USDT` pair, one open position and a bounded
stake. `dry_run: false` is rejected. The optional `hk_levels.key` is application
supplied; an omitted key stays omitted. Never commit it or put it in logs.

## Historical public wall proxy

This is a historical public wall proxy, not an API replay or live performance.
The ledger retains actual public wall publications but not their original
snapshot age. Unknown time and delay remain null. The pair is reconstructed
with the unchanged public selector. Ambiguous observations become gaps.

| UTC period | Native Freqtrade net result, USDT |
| --- | ---: |
| November 5, 2026 | -4.01 |
| November 6, 2026 | -0.38 |
| Full window | -4.38 |

The fixed cohort uses real Bybit BTC/USDT spot candles. Starting simulated
cash was 1000 USDT, stake 100 USDT. All 5 closed positions lost. Assumed costs
are 0.10 percent fees plus a 0.05 percent adverse execution allowance per side,
encoded as a combined fee in native Freqtrade. Displayed daily numbers are
rounded; the result record keeps exact results. This does not establish a trading
advantage.

[All positions, losing periods and costs](../../strategies/RESULTS.md) are public.
Exchange price data is not included. Bring your own. API snapshot capture began on
November 7, 2026. No second table from it has been published here.

Affiliation: this example is maintained by Hunter Killer.
