# Coinranking API code examples

Working examples in JavaScript (Node 18+, Deno, Bun, or server-side) and Python 3.9+. Every example reads the key from `COINRANKING_API_KEY`.

## JavaScript

### Client with error handling

```js
const BASE = 'https://api.coinranking.com/v2';

export async function coinranking(path, params = {}) {
  const url = new URL(BASE + path);
  for (const [key, value] of Object.entries(params)) {
    if (Array.isArray(value)) value.forEach((v) => url.searchParams.append(`${key}[]`, v));
    else if (value !== undefined) url.searchParams.set(key, value);
  }
  const res = await fetch(url, {
    headers: { 'x-access-token': process.env.COINRANKING_API_KEY },
  });
  const body = await res.json();
  if (body.status !== 'success') {
    const code = body.code ?? body.type;
    const error = new Error(`Coinranking ${res.status} ${code}: ${body.message}`);
    error.code = code;
    error.status = res.status;
    throw error;
  }
  return body; // { status, data, pagination? }
}
```

### Find a coin's UUID, then get its price

```js
const { data } = await coinranking('/search-suggestions', { query: 'solana' });
const coin = data.coins.find((c) => c.symbol === 'SOL');

const price = await coinranking(`/coin/${coin.uuid}/price`);
console.log(`${coin.name}: $${Number(price.data.price).toFixed(2)}`);
```

### Price history for a chart

```js
const BTC = 'Qwsogvtv82FCd';
const { data } = await coinranking(`/coin/${BTC}/price-history`, { timePeriod: '30d' });

// Oldest first, skip gaps (price can be null)
const points = data.history
  .filter((p) => p.price !== null)
  .map((p) => ({ time: new Date(p.timestamp * 1000), price: Number(p.price) }))
  .reverse();
```

### Several coins in one request

```js
const { data } = await coinranking('/coins', {
  uuids: ['Qwsogvtv82FCd', 'razxDUgYGNAdQ'],
  referenceCurrencyUuid: '5k-_VTxqtCEI', // EUR
});
for (const c of data.coins) console.log(c.symbol, c.price, `${c.change}%`);
```

### All coins with cursor pagination

```js
async function* allCoins(params = {}) {
  let cursor;
  do {
    const body = await coinranking('/coins', { limit: 100, ...params, cursor });
    yield* body.data.coins;
    cursor = body.pagination?.hasNextPage ? body.pagination.nextCursor : undefined;
  } while (cursor);
}

for await (const coin of allCoins({ orderBy: 'marketCap' })) {
  // each page costs 1 credit per 500 coins returned
}
```

### Live prices over Server-Sent Events (server-side)

```js
const url = 'https://api.coinranking.com/v2/real-time/sse/rates'
  + '?currency-uuids[]=Qwsogvtv82FCd&currency-uuids[]=razxDUgYGNAdQ&throttle=10s';
const res = await fetch(url, { headers: { 'x-access-token': process.env.COINRANKING_API_KEY } });
if (!res.ok) throw new Error(`Stream rejected: ${res.status} ${await res.text()}`);

const decoder = new TextDecoder();
let buffer = '';
for await (const chunk of res.body) {
  buffer += decoder.decode(chunk, { stream: true });
  const lines = buffer.split('\n');
  buffer = lines.pop();
  for (const line of lines) {
    if (!line.startsWith('data:')) continue;
    const msg = JSON.parse(line.slice(5));
    if (msg.type === 'rate') console.log(msg.currencyUuid, msg.price);
  }
}
```

## Python

### Client with error handling

```python
import os
import requests

BASE = "https://api.coinranking.com/v2"
session = requests.Session()
session.headers["x-access-token"] = os.environ["COINRANKING_API_KEY"]


class CoinrankingError(Exception):
    def __init__(self, status, code, message):
        super().__init__(f"Coinranking {status} {code}: {message}")
        self.status, self.code = status, code


def coinranking(path, **params):
    # Lists go in as key[]=a&key[]=b
    query = {f"{k}[]" if isinstance(v, list) else k: v for k, v in params.items() if v is not None}
    res = session.get(BASE + path, params=query, timeout=10)
    body = res.json()
    if body.get("status") != "success":
        raise CoinrankingError(res.status_code, body.get("code") or body.get("type"), body.get("message"))
    return body  # {"status", "data", "pagination"?}
```

### Current price and 1-year history

```python
from decimal import Decimal

BTC = "Qwsogvtv82FCd"
price = Decimal(coinranking(f"/coin/{BTC}/price")["data"]["price"])

history = coinranking(f"/coin/{BTC}/price-history", timePeriod="1y")["data"]["history"]
points = [(p["timestamp"], Decimal(p["price"])) for p in reversed(history) if p["price"] is not None]
```

### Top 10 coins by market cap

```python
data = coinranking("/coins", orderBy="marketCap", limit=10)["data"]
for c in data["coins"]:
    print(c["rank"], c["symbol"], c["price"], f'{c["change"]}%')
```

### Handling plan limits

```python
try:
    candles = coinranking(f"/coin/{BTC}/ohlcv", interval="day", limit=30)
except CoinrankingError as e:
    if e.code == "FORBIDDEN":
        print("OHLCV needs the Growth plan: https://coinranking.com/api/pricing")
    elif e.code == "PREVIEW_LIMIT_REACHED":
        print("Today's 5 free previews are used; they reset at 00:00 UTC.")
    elif e.code == "credits_exhausted":
        print("Monthly credits are used up.")
    else:
        raise
```
