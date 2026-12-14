---
name: crypto-market-report
description: >-
  Use when the user wants a crypto market summary, update or briefing: "how is the
  crypto market today", "daily crypto report", "morning market update", "what moved
  in crypto this week", including when it runs as a scheduled task. Builds a short
  report from live Coinranking data: total market cap, Bitcoin dominance, Bitcoin
  and Ethereum price, top gainers and losers, and trending coins.
when_to_use: >-
  For example "give me a crypto market update", "daily crypto report at 8am",
  "weekly crypto recap every Monday", "what happened in crypto overnight".
---

# Crypto market report

A short, factual overview of the crypto market from the Coinranking tools. It works the same in a chat and in a scheduled task. Each tool call counts as one API request on the user's plan, so a report uses about six.

## If the tools are missing

This skill needs the Coinranking tools (`search`, `list_coins` and the others). If they aren't available, don't guess prices or use old numbers. Tell the user to add the Coinranking connector: in Claude under Settings > Connectors, or in Claude Code with `claude mcp add --transport http coinranking https://mcp.coinranking.com/mcp` and then `/mcp` to sign in. Then ask again.

## Period

Use 24h for a daily or "today" report, 7d for a weekly one. If the user asked for something else ("since Friday", "this month"), pick the closest `timePeriod`. Use the same period for every call.

## Calls

1. `get_global_stats`: total market cap, 24h volume, Bitcoin dominance, and the total market cap change.
2. `list_coins` with `uuids` set to Bitcoin (`Qwsogvtv82FCd`) and Ethereum (`razxDUgYGNAdQ`) and the chosen `timePeriod`: their price and change.
3. `list_coins` with `orderBy: change`, `orderDirection: desc`, `limit: 5`, `minMarketCap: 100000000`: top gainers. The market cap floor keeps tiny coins out.
4. The same call with `orderDirection: asc`: top losers.
5. `get_trending_coins` with `limit: 5`.

If the user named coins they follow, add one `list_coins` call with their `uuids` (find unknown ones with `search` once and reuse the UUID).

## Report

Keep it scannable, in this order:

- **Market:** total market cap and its change, Bitcoin dominance.
- **Bitcoin and Ethereum:** price and change.
- **Gainers** and **losers:** name, symbol, change, price.
- **Trending:** names only, unless something stands out.
- **One or two lines** on what stands out, based only on the numbers above.

Format prices with significant digits, so a coin at $0.00004 doesn't show as $0.00. Say which period the changes cover and when the data was fetched. Use the user's currency if they gave one (find its UUID with `list_reference_currencies`).

Stick to the data. Don't predict prices or tell the user to buy or sell.

## As a scheduled task

When the user wants this every day or week, suggest setting it up as a scheduled task in Claude, with a prompt such as "Give me a crypto market report for the last 24 hours, plus my coins: BTC, ETH, SOL". The report then arrives without them asking.
