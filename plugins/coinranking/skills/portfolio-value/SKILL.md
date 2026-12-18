---
name: portfolio-value
description: >-
  Use when the user wants to know what their crypto is worth or to convert an
  amount: "what are my 0.5 BTC and 3 ETH worth", "value my crypto in euros",
  "how much is 1,000 DOGE in dollars", "convert 2 ETH to BTC", "how much did my
  coins gain this week". Values the amounts the user gives with live Coinranking
  prices in any currency, without connecting a wallet or exchange.
when_to_use: >-
  For example "I have 0.2 BTC, 5 SOL and 1,000 ADA, what is that in EUR", "what was
  my 1 ETH worth a year ago", "convert 500 USDT to Japanese yen".
---

# Portfolio value

The value of amounts the user types in, with live prices from the Coinranking tools. It never asks for a wallet address, exchange login or key, and it can't see the user's holdings: it only uses the amounts in the conversation.

## If the tools are missing

This skill needs the Coinranking tools (`search`, `list_coins` and the others). If they aren't available, don't guess prices or use old numbers. Tell the user to add the [Coinranking connector](https://claude.ai/directory/coinranking) from the Claude directory and sign in to their Coinranking account, then ask again.

## Steps

1. **Read the amounts.** Take each coin and amount the user gave. If an amount is missing, ask once for it. Don't guess holdings.
2. **Find the currency.** Default US Dollar. For another one, call `list_reference_currencies` with `search` (for example `EUR`) and use its UUID. A coin works as the currency too, for "in BTC".
3. **Find the coin UUIDs.** Call `search` for each coin you don't know yet and pick the match with the highest market cap unless the user meant another. Bitcoin is `Qwsogvtv82FCd`, Ethereum is `razxDUgYGNAdQ`.
4. **One call for the prices:** `list_coins` with `uuids`, `referenceCurrencyUuid` and the period the user asked about (default `24h`). This is one API request however many coins there are.
5. **A past value:** for "what was it worth on a date", call `get_coin_price` with `timestamp` for each coin. How far back depends on the user's plan.

## Answer

- A table: coin, amount, price, value, change over the period.
- The total value, and the total change in value over the period.
- Each coin's share of the total when there are three or more coins.
- Format small prices with significant digits, so $0.00004 doesn't show as $0.00. Say when the prices were fetched.

For a single conversion ("how much is 2 ETH in BTC"), one line with the result and the price used is enough.

Stick to the data. Don't tell the user to buy, sell or rebalance, and don't predict what the portfolio will be worth.

## As a scheduled task

For a daily or weekly value update, suggest a scheduled task with the amounts in its prompt, for example "Value 0.5 BTC, 3 ETH and 20 SOL in EUR and show the change since yesterday".
