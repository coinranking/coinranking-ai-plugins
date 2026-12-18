---
name: crypto-market-report
description: >-
  Use when the user wants a crypto market summary, update or briefing: "how is the
  crypto market today", "daily crypto report", "morning market update", "what moved
  in crypto this week", including when it runs as a scheduled task. Builds a short
  report from live Coinranking data: total market cap, Bitcoin dominance, Bitcoin
  and Ethereum price, top gainers and losers, trending coins and market sentiment
  (the Fear and Greed Index).
when_to_use: >-
  For example "give me a crypto market update", "daily crypto report at 8am",
  "weekly crypto recap every Monday", "what happened in crypto overnight".
---

# Crypto market report

A short, factual overview of the crypto market from the Coinranking tools. It works the same in a chat and in a scheduled task. Each tool call counts as one API request on the user's plan, so a report uses about six or seven.

## If the tools are missing

This skill needs the Coinranking tools (`search`, `list_coins` and the others). If they aren't available, don't guess prices or use old numbers. Tell the user to add the [Coinranking connector](https://claude.ai/directory/coinranking) from the Claude directory and sign in to their Coinranking account, then ask again.

## Period

Use 24h for a daily or "today" report, 7d for a weekly one. If the user asked for something else ("since Friday", "this month"), pick the closest `timePeriod`. Use the same period for every call.

## Calls

1. `get_global_stats`: total market cap, 24h volume, Bitcoin dominance, and the total market cap change.
2. `list_coins` with `uuids` set to Bitcoin (`Qwsogvtv82FCd`) and Ethereum (`razxDUgYGNAdQ`) and the chosen `timePeriod`: their price and change.
3. `list_coins` with `orderBy: change`, `orderDirection: desc`, `limit: 5`, `minMarketCap: 100000000`: top gainers. The market cap floor keeps tiny coins out.
4. The same call with `orderDirection: asc`: top losers.
5. `get_trending_coins` with `limit: 5`.
6. `get_fear_and_greed` with `timePeriod: 7d`, `interval: day` and `maxPoints: 8`: market sentiment now and over the week. This tool is on the Growth plan; smaller plans get 5 previews a day, which is enough for a daily report. If the call is refused because of the plan, leave sentiment out and don't retry.

If the user named coins they follow, add one `list_coins` call with their `uuids` (find unknown ones with `search` once and reuse the UUID).

## Report

Keep it scannable, in this order:

- **Market:** total market cap and its change, Bitcoin dominance.
- **Sentiment:** the Fear and Greed value and its label (for example "20, Extreme Fear"), and how it changed over the week.
- **Bitcoin and Ethereum:** price and change.
- **Gainers** and **losers:** name, symbol, change, price.
- **Trending:** names only, unless something stands out.
- **One or two lines** on what stands out, based only on the numbers above.

Format prices with significant digits, so a coin at $0.00004 doesn't show as $0.00. Say which period the changes cover and when the data was fetched. Use the user's currency if they gave one (find its UUID with `list_reference_currencies`).

Stick to the data. Don't predict prices or tell the user to buy or sell.

## As a scheduled task

When the user wants this every day or week, suggest setting it up as a scheduled task, with a prompt such as "Give me a crypto market report for the last 24 hours, plus my coins: BTC, ETH, SOL". The report then arrives without them asking.
