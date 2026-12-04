# Coinranking API code examples

Tested examples in JavaScript (Node 18+, Deno or Bun, as ES modules) and Python 3.9+ with `requests`. Every example reads the key from `COINRANKING_API_KEY` and runs on the Free plan unless it says otherwise. Run them on a server, never in browser or app code.

## JavaScript

### Client

Retries only what is worth retrying (rate limits and server errors), with a timeout and a clear error for everything else.

```js
const BASE = 'https://api.coinranking.com/v2';
const KEY = process.env.COINRANKING_API_KEY;
if (!KEY) throw new Error('Set COINRANKING_API_KEY. Get a free key at https://account.coinranking.com/create-developer-account');

export class CoinrankingError extends Error {
  constructor(status, code, message) {
    super(`Coinranking ${status} ${code}: ${message}`);
    this.status = status;
    this.code = code;
  }
}

export async function coinranking(path, params = {}, attempt = 1) {
  const url = new URL(BASE + path);
  for (const [key, value] of Object.entries(params)) {
    if (Array.isArray(value)) value.forEach((v) => url.searchParams.append(`${key}[]`, v));
    else if (value !== undefined) url.searchParams.set(key, value);
  }
  const res = await fetch(url, {
    headers: { 'x-access-token': KEY },
    signal: AbortSignal.timeout(10_000),
  });
  let body;
  try {
    body = await res.json();
  } catch {
    body = { message: `Non-JSON response (${res.status})` };
  }
  if (res.ok && body.status === 'success') return body; // { status, data, pagination? }

  const code = body.code ?? body.type ?? 'UNKNOWN';
  const wait = Number(res.headers.get('retry-after')) || 2 ** attempt;
  const retryable = res.status >= 500 || code === 'RATE_LIMIT_EXCEEDED';
  if (retryable && attempt < 3 && wait <= 60) {
    await new Promise((r) => setTimeout(r, wait * 1000));
    return coinranking(path, params, attempt + 1);
  }
  throw new CoinrankingError(res.status, code, body.message);
}
```

### Find a coin by name or symbol

Symbols aren't unique. Return candidates, and let the user pick when there is more than one good match.

```js
export async function findCoins(query) {
  const { data } = await coinranking('/search-suggestions', { query, types: ['coins'] });
  const q = query.toLowerCase();
  const exact = data.coins.filter((c) => c.symbol.toLowerCase() === q || c.name.toLowerCase() === q);
  return exact.length ? exact : data.coins.slice(0, 3); // ranked, best first
}

const [sol] = await findCoins('solana');
const { data } = await coinranking(`/coin/${sol.uuid}/price`);
console.log(sol.name, formatUsd(data.price));
```

### Format prices

```js
export function formatUsd(value) {
  if (value === null || value === undefined) return 'n/a';
  return new Intl.NumberFormat('en-US', {
    style: 'currency', currency: 'USD', maximumSignificantDigits: 6,
  }).format(Number(value)); // $97,123.5 and $0.0000123456
}

export function formatChange(change) {
  return change === null ? 'n/a' : `${Number(change) > 0 ? '+' : ''}${change}%`;
}
```

### Price history for a 30-day chart (works on Free)

On Free, history keeps the newest 100 points, so `30d` (hourly) only covers ~4 days. `3m` returns 8-hour points and covers ~33 days.

```js
const BTC = 'Qwsogvtv82FCd';
const { data } = await coinranking(`/coin/${BTC}/price-history`, { timePeriod: '3m' });

const since = Date.now() / 1000 - 30 * 86400;
const points = data.history
  .filter((p) => p.price !== null && p.timestamp >= since)
  .map((p) => ({ time: new Date(p.timestamp * 1000), price: Number(p.price) }))
  .reverse(); // API is newest first; charts want oldest first
```

On a paid plan, `timePeriod: '30d'` returns the full 720 hourly points.

### Several coins in one request, in euros

```js
const { data } = await coinranking('/coins', {
  uuids: ['Qwsogvtv82FCd', 'razxDUgYGNAdQ'],
  referenceCurrencyUuid: '5k-_VTxqtCEI', // EUR
  timePeriod: '24h',
});
for (const c of data.coins) console.log(c.symbol, c.price, formatChange(c.change));
```

`/coins` only returns tier 1 and 2 coins unless you add `tiers: ['1', '2', '3']`. If a requested UUID is missing from the result, it is probably tier 3.

### Top gainers in the last 24 hours

```js
const { data } = await coinranking('/coins', { orderBy: 'change', timePeriod: '24h', limit: 10 });
```

Results are sorted by tier first, so this lists the biggest gainers among tier 1 coins. For losers add `orderDirection: 'asc'`; for tier 2 gainers add `tiers: ['2']`.

### All coins with cursor pagination

```js
async function* allCoins(params = {}) {
  let cursor;
  do {
    const body = await coinranking('/coins', { limit: 100, ...params, cursor });
    yield* body.data.coins;
    cursor = body.pagination.hasNextPage ? body.pagination.nextCursor : undefined;
  } while (cursor);
}

for await (const coin of allCoins({ orderBy: 'marketCap' })) {
  // Each page is a request. Use limit 5,000 on paid plans to need fewer.
}
```

### Next.js Route Handler with shared caching

The key stays on the server and all visitors share one upstream call per minute.

```ts
// app/api/prices/route.ts
const COINS = ['Qwsogvtv82FCd', 'razxDUgYGNAdQ'];

export async function GET() {
  const url = new URL('https://api.coinranking.com/v2/coins');
  COINS.forEach((uuid) => url.searchParams.append('uuids[]', uuid));

  const res = await fetch(url, {
    headers: { 'x-access-token': process.env.COINRANKING_API_KEY! },
    next: { revalidate: 60 },
  });
  if (!res.ok) return Response.json({ error: 'Price data unavailable' }, { status: 502 });

  const { data } = await res.json();
  return Response.json(
    data.coins.map((c: any) => ({ uuid: c.uuid, symbol: c.symbol, iconUrl: c.iconUrl, price: c.price, change: c.change })),
  );
}
```

The browser calls `/api/prices`. Show "Data from Coinranking" with a link near the prices.

### Live prices over Server-Sent Events (server-side)

Fetch current prices over REST on start so the page isn't empty while the stream connects. Reconnects with backoff, and stops on errors that a retry won't fix.

```js
const uuids = ['Qwsogvtv82FCd', 'razxDUgYGNAdQ'];

export async function streamRates(onRate) {
  const url = new URL('https://api.coinranking.com/v2/real-time/sse/rates');
  uuids.forEach((u) => url.searchParams.append('currency-uuids[]', u)); // no throttle: plan's fastest
  let delay = 1;

  while (true) {
    try {
      const res = await fetch(url, { headers: { 'x-access-token': KEY } });
      if ([401, 403].includes(res.status) || (res.status === 429 && (await res.text()).includes('credits_exhausted'))) {
        throw new Error(`Stream refused (${res.status}); not retrying`);
      }
      if (!res.ok) throw Object.assign(new Error(`Stream ${res.status}`), { retry: true });

      delay = 1;
      const decoder = new TextDecoder();
      let buffer = '';
      for await (const chunk of res.body) {
        buffer += decoder.decode(chunk, { stream: true });
        const lines = buffer.split('\n');
        buffer = lines.pop();
        for (const line of lines) {
          if (!line.startsWith('data:')) continue;
          const msg = JSON.parse(line.slice(5));
          if (msg.type === 'rate') onRate(msg); // { currencyUuid, price, volume } in USD
        }
      }
    } catch (err) {
      if (!err.retry && err.name !== 'TypeError') throw err; // TypeError: network drop
    }
    await new Promise((r) => setTimeout(r, delay * 1000));
    delay = Math.min(delay * 2, 60);
  }
}
```

Run one stream per server and fan it out to browsers (your own SSE route or WebSocket). On Free that one connection updates every 60 seconds.

### RSI-14 on the Free plan

`/indicators/:uuid/rsi` needs the Growth plan. Daily closes from `price-history` cover RSI-14 on any plan.

```js
const { data } = await coinranking(`/coin/${BTC}/price-history`, { timePeriod: '1y' });
const closes = data.history.filter((p) => p.price !== null).map((p) => Number(p.price)).reverse();

function rsi(values, period = 14) {
  let gain = 0, loss = 0;
  for (let i = 1; i <= period; i++) {
    const d = values[i] - values[i - 1];
    d > 0 ? (gain += d) : (loss -= d);
  }
  gain /= period; loss /= period;
  for (let i = period + 1; i < values.length; i++) {
    const d = values[i] - values[i - 1];
    gain = (gain * (period - 1) + Math.max(d, 0)) / period;
    loss = (loss * (period - 1) + Math.max(-d, 0)) / period;
  }
  return loss === 0 ? 100 : 100 - 100 / (1 + gain / loss);
}

console.log('RSI-14:', rsi(closes).toFixed(1));
```

The last point is the current, unfinished day. Results can differ slightly from exchange charts that use their own closes.

## Python

### Client

```python
import os
import time

import requests

BASE = "https://api.coinranking.com/v2"
KEY = os.environ.get("COINRANKING_API_KEY")
if not KEY:
    raise RuntimeError("Set COINRANKING_API_KEY. Get a free key at https://account.coinranking.com/create-developer-account")

session = requests.Session()
session.headers["x-access-token"] = KEY


class CoinrankingError(Exception):
    def __init__(self, status, code, message):
        super().__init__(f"Coinranking {status} {code}: {message}")
        self.status, self.code = status, code


def coinranking(path, **params):
    # Lists go in as key[]=a&key[]=b
    query = {f"{k}[]" if isinstance(v, list) else k: v for k, v in params.items() if v is not None}
    for attempt in range(1, 4):
        res = session.get(BASE + path, params=query, timeout=10)
        try:
            body = res.json()
        except ValueError:
            body = {"message": f"Non-JSON response ({res.status_code})"}
        if res.ok and body.get("status") == "success":
            return body  # {"status", "data", "pagination"?}
        code = body.get("code") or body.get("type") or "UNKNOWN"
        wait = int(res.headers.get("retry-after") or 2 ** attempt)
        if (res.status_code >= 500 or code == "RATE_LIMIT_EXCEEDED") and attempt < 3 and wait <= 60:
            time.sleep(wait)
            continue
        raise CoinrankingError(res.status_code, code, body.get("message"))
```

### Current price and daily history

```python
from decimal import Decimal

BTC = "Qwsogvtv82FCd"
price = Decimal(coinranking(f"/coin/{BTC}/price")["data"]["price"])

# On Free this returns the newest 100 days; paid plans get the full year.
history = coinranking(f"/coin/{BTC}/price-history", timePeriod="1y")["data"]["history"]
points = [(p["timestamp"], Decimal(p["price"])) for p in reversed(history) if p["price"] is not None]
```

### Top 10 coins by market cap

```python
coins = coinranking("/coins", orderBy="marketCap", limit=10)["data"]["coins"]
for c in coins:
    change = "n/a" if c["change"] is None else f'{c["change"]}%'
    print(c["rank"], c["symbol"], c["price"], change, c["24hVolume"])
```

### Handling plan limits

Growth endpoints succeed 5 times a day on lower plans, so the limit shows up after a few calls, not on the first.

```python
try:
    candles = coinranking(f"/coin/{BTC}/ohlcv", interval="day", limit=30)
except CoinrankingError as e:
    if e.code == "UNAUTHORIZED":
        print("Invalid API key.")
    elif e.code == "PREVIEW_LIMIT_REACHED":
        print("Today's 5 previews of this endpoint are used (reset 00:00 UTC). OHLCV needs the Growth plan.")
    elif e.code in ("FORBIDDEN", "PLAN_RESPONSE_LIMIT"):
        print(f"Not available on this plan: {e}. See https://coinranking.com/api/pricing")
    elif e.code == "credits_exhausted":
        print("Monthly credits are used up. Wait for the reset or upgrade.")
    else:
        raise
```

## Migrating from CoinGecko

| CoinGecko | Coinranking |
| --- | --- |
| `/simple/price?ids=bitcoin,ethereum&vs_currencies=usd` | `/coins?uuids[]=Qwsogvtv82FCd&uuids[]=razxDUgYGNAdQ` |
| `/coins/markets?vs_currency=usd` | `/coins` |
| `/coins/{id}` | `/coin/:uuid` |
| `/coins/{id}/market_chart?days=30` | `/coin/:uuid/price-history?timePeriod=30d` (prices only; market cap history needs Growth) |
| `/coins/{id}/ohlc` | `/coin/:uuid/ohlcv` (Growth) |
| `/search?query=` | `/search-suggestions?query=` |
| `/search/trending` | `/coins/trending` |
| `/global` | `/stats` |
| `/exchanges` | `/exchanges` (Growth) |

- **IDs:** map CoinGecko IDs once with `GET /coins?coinGeckoIds[]=bitcoin&coinGeckoIds[]=ethereum&tiers[]=1&tiers[]=2&tiers[]=3&limit=100` (up to 100 IDs per call; tier 3 needs a key). Each returned coin has `coinGeckoId` and `uuid`; store the pairs.
- **Currency:** `vs_currencies=eur` becomes `referenceCurrencyUuid=5k-_VTxqtCEI`, one currency per request. Find other currency UUIDs with `GET /reference-currencies`.
- **Fields:** `current_price` is `price`, `market_cap` is `marketCap`, `total_volume` is `24hVolume`, `price_change_percentage_24h` is `change` with `timePeriod=24h`, `image` is `iconUrl`. Coinranking returns these as strings.
- **Time:** CoinGecko charts use milliseconds and oldest first. Coinranking uses seconds and newest first.
