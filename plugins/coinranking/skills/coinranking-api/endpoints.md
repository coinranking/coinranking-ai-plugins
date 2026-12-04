# Coinranking API endpoints

Every public endpoint, with the plans that can use it in production. Paths are relative to `https://api.coinranking.com/v2`. "Growth+" means Growth, Professional and Enterprise; Free, Basic and Startup accounts get 5 successful preview requests per endpoint per UTC day for testing. Fetch the linked markdown docs for full parameters and response fields.

## Common parameters

| Parameter | Used on | Values |
| --- | --- | --- |
| `referenceCurrencyUuid` | Nearly all price endpoints | Fiat or coin UUID, default USD `yhjMzLPhuIDl` |
| `timePeriod` | `/coins`, `/coin/:uuid`, `/stats` (for `change`) | `1h`, `3h`, `12h`, `24h`, `7d`, `30d`, `3m`, `1y`, `3y`, `5y` |
| `timePeriod` | `/coin/:uuid/price-history` | Same, plus `all` (Startup and higher) |
| `interval` | `/coin/:uuid/ohlcv` | `minute`, `5minutes`, `hour`, `8hours`, `day`, `week`, `month`; plus `limit`, and `from`/`to` in unix seconds |
| `timestamp` | `/coin/:uuid/price` | Unix seconds; returns the closing price of the last minute, hour or day bucket at or before it. A future time returns `PRICE_NOT_FOUND` |
| `orderBy` | `/coins` | `price`, `marketCap`, `24hVolume`, `change`, `listedAt`; with `orderDirection` `desc` or `asc` |
| `uuids[]`, `symbols[]`, `tags[]`, `blockchains[]`, `tiers[]` | `/coins` | Filters; `tiers[]` takes 1, 2, 3 (default 1 and 2) |
| `coinGeckoIds[]`, `coinMarketCapIds[]`, `contractAddresses[]` | `/coins` | Look coins up by another provider's ID or by contract |
| `limit` | Lists | Default 50 on most lists (20 on `/reference-currencies` and the history lists, max 50 on `/coins/new`). Max 100 on Free, 5,000 on paid plans |
| `cursor` | Lists | `pagination.nextCursor` from the previous page; keep the same `orderBy` and filters |
| `query` | `/search-suggestions` | Name, symbol or contract address; optional `types[]` |

## Coins

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /coin/:uuid` | All plans | [docs](https://coinranking.com/api/documentation/coins/coin-details.md) |
| `GET /coin/:uuid/exchanges` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-exchange-listings.md) |
| `GET /coin/:uuid/fiat-prices` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-fiat-prices.md) |
| `GET /coin/:uuid/gains-and-losses` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-gains-and-losses.md) |
| `GET /coin/:uuid/issuance-blockchains` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-blockchains.md) |
| `GET /coin/:uuid/market-cap-history` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-market-cap-history.md) |
| `GET /coin/:uuid/markets` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-market-listings.md) |
| `GET /coin/:uuid/modifiers` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-supply-modifiers.md) |
| `GET /coin/:uuid/ohlcv` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-ohlcv.md) |
| `GET /coin/:uuid/price` | All plans | [docs](https://coinranking.com/api/documentation/coins/coin-price.md) |
| `GET /coin/:uuid/price-history` | All plans | [docs](https://coinranking.com/api/documentation/coins/coin-price-history.md) |
| `GET /coin/:uuid/rank-history` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-rank-history.md) |
| `GET /coin/:uuid/supply-history` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-supply-history.md) |
| `GET /coin/:uuid/trading-volume-history` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/coins/coin-trading-volume-history.md) |
| `GET /coins` | All plans | [docs](https://coinranking.com/api/documentation/coins/coins.md) |
| `GET /coins/new` | All plans | |
| `GET /coins/trending` | All plans | [docs](https://coinranking.com/api/documentation/coins/trending-coins.md) |

## Global stats

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /stats` | All plans | [docs](https://coinranking.com/api/documentation/stats/stats.md) |
| `GET /stats/bitcoin-dominance-history` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/stats/bitcoin-dominance-history.md) |
| `GET /stats/coins` | All plans | [docs](https://coinranking.com/api/documentation/stats/stats-selection-of-coins.md) |
| `GET /stats/global-market-caps` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/stats/global-market-cap-history.md) |
| `GET /stats/global-trading-volumes` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/stats/global-trading-volume-history.md) |

## Search and reference

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /mappings/:provider/coin/:id` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/mappings/coin.md) |
| `GET /reference-currencies` | All plans | [docs](https://coinranking.com/api/documentation/reference-currencies.md) |
| `GET /search-suggestions` | All plans | [docs](https://coinranking.com/api/documentation/search-suggestions.md) |

## Categories

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /tag/:slug` | All plans | [docs](https://coinranking.com/api/documentation/tags/tag-details.md) |
| `GET /tags` | All plans | [docs](https://coinranking.com/api/documentation/tags/tags.md) |

## Blockchains

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /blockchain/:blockchain/:address` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/blockchains/blockchain-contract-address.md) |
| `GET /blockchain/:name` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/blockchains/blockchain-details.md) |
| `GET /blockchains` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/blockchains/blockchains.md) |

## Exchanges

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /exchange/:uuid` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/exchanges/exchange-details.md) |
| `GET /exchange/:uuid/coins` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/exchanges/exchange-coin-listings.md) |
| `GET /exchange/:uuid/coins/new` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/exchanges/exchange-new-coin-listings.md) |
| `GET /exchange/:uuid/markets` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/exchanges/exchange-list-of-markets.md) |
| `GET /exchanges` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/exchanges/exchanges.md) |

## DEXs

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /dex-protocols` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/dexs/dex-protocols.md) |
| `GET /dex/:uuid` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/dexs/dex-details.md) |
| `GET /dex/:uuid/coins` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/dexs/dex-coin-listings.md) |
| `GET /dex/:uuid/coins/new` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/dexs/dex-new-coin-listings.md) |
| `GET /dex/:uuid/markets` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/dexs/dex-list-of-markets.md) |
| `GET /dexs` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/dexs/dexs.md) |

## Markets

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /market/:uuid` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/markets/market-details.md) |
| `GET /markets` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/markets/markets.md) |

## Futures

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /futures/coin/:uuid` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-coin-details.md) |
| `GET /futures/coin/:uuid/exchanges` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-coin-exchanges.md) |
| `GET /futures/coin/:uuid/markets` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-coin-markets.md) |
| `GET /futures/coin/:uuid/ohlcv` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-coin-ohlcv.md) |
| `GET /futures/coins` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-coins.md) |
| `GET /futures/exchange/:uuid/coins` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-exchange-coins.md) |
| `GET /futures/exchange/:uuid/markets` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-exchange-markets.md) |
| `GET /futures/exchanges` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-exchanges.md) |
| `GET /futures/market/:uuid` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-market-details.md) |
| `GET /futures/markets` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/futures/futures-markets.md) |

## Indicators

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /indicators/:uuid/atr` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/indicators/coin-atr.md) |
| `GET /indicators/:uuid/macd` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/indicators/coin-macd.md) |
| `GET /indicators/:uuid/moving-averages` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/indicators/coin-moving-averages.md) |
| `GET /indicators/:uuid/rsi` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/indicators/coin-rsi.md) |
| `GET /indicators/:uuid/supertrend` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/indicators/coin-supertrend.md) |
| `GET /indicators/fear-and-greed` | Growth+ (5 daily previews on lower plans) | [docs](https://coinranking.com/api/documentation/indicators/fear-and-greed.md) |

## Other

| Endpoint | Plan | Docs |
| --- | --- | --- |
| `GET /assets` | All plans | [docs](https://coinranking.com/api/documentation/assets.md) |
| `GET /bulk/coins` | Professional+ | [docs](https://coinranking.com/api/documentation/bulk.md) |

## Real-time streaming

Streams are not REST endpoints: `GET /real-time/rates` returns 404. Connect over Server-Sent Events or WebSocket, with the key in the `x-access-token` header.

| Stream | SSE | WebSocket | Plan | Docs |
| --- | --- | --- | --- | --- |
| Coin prices (USD) | `GET /real-time/sse/rates` | `wss://api.coinranking.com/v2/real-time/rates` | All plans | [docs](https://coinranking.com/api/documentation/real-time/rates.md) |
| Fiat exchange rates | `GET /real-time/sse/exchange-rates` | `wss://api.coinranking.com/v2/real-time/exchange-rates` | All plans | [docs](https://coinranking.com/api/documentation/real-time/exchange-rates.md) |
| Market tickers | `GET /real-time/sse/tickers` | `wss://api.coinranking.com/v2/real-time/tickers` | All plans | [docs](https://coinranking.com/api/documentation/real-time/tickers.md) |

Parameters: `currency-uuids[]` (up to 100) or `list=all`, and optional `throttle` (`1s`, `5s`, `10s`, `30s`, `60s`; omit it to get the plan's fastest). Per plan: Free 60s and 1 connection, Basic 10s and 2, Startup 5s and 5, Growth 1s and 10, Professional 1s and 20. Each delivered message costs 0.05 credits on Free, 0.025 on Basic, 0.01 on Startup, 0.005 on Growth and 0.0025 on Professional. Transport details: [SSE](https://coinranking.com/api/documentation/real-time/server-sent-events.md), [WebSocket](https://coinranking.com/api/documentation/real-time/websockets.md).

## Older paths

Existing code may use these. They still work and return the same data as the current path; use the current path in new code.

| Older path | Current path |
| --- | --- |
| `/coin/:uuid/history` | `/coin/:uuid/price-history` |
| `/coin/:uuid/ohlc` | `/coin/:uuid/ohlcv` |
| `/coin/:uuid/historic-price` | `/coin/:uuid/price` |
| `/coin/:uuid/supplies` | `/coin/:uuid/supply-history` |
| `/coin/:uuid/market-caps` | `/coin/:uuid/market-cap-history` |
| `/coin/:uuid/ranks` | `/coin/:uuid/rank-history` |
| `/historical/marketCaps` | `/stats/global-market-caps` |
| `/metadata/coins` (deprecated) | `/bulk/coins` |

Source: Coinranking's endpoint access configuration, December 2026. If a call returns `FORBIDDEN` for an endpoint listed here as available, the account may be on a legacy or custom plan: check the dashboard.
