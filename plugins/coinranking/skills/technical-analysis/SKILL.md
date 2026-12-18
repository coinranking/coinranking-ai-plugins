---
name: technical-analysis
description: >-
  Use when the user wants technical indicators or chart analysis for a coin: "what
  is the RSI of Bitcoin", "is ETH overbought", "MACD for Solana", "Bitcoin 50 and
  200 day moving average", "support and resistance for XRP", "technical analysis
  of DOGE". Reads RSI, MACD, moving averages, ATR, Supertrend and candles from
  Coinranking and explains what they show, without trading advice.
when_to_use: >-
  For example "give me a technical analysis of Bitcoin on the daily chart", "is
  Solana oversold this week", "where are the recent highs and lows of ETH".
---

# Technical analysis

A factual reading of a coin's indicators and recent candles from the Coinranking tools.

## If the tools are missing

This skill needs the Coinranking tools (`search`, `list_coins` and the others). If they aren't available, don't guess prices or use old numbers. Tell the user to add the [Coinranking connector](https://claude.ai/directory/coinranking) from the Claude directory and sign in to their Coinranking account, then ask again.

## Plan access

`get_indicator` and `get_ohlcv` are on the Growth plan. Smaller plans get 5 previews a day across these tools, so use as few calls as the question needs: one indicator for "what is the RSI", three or four calls for a full analysis. If a call is refused because of the plan, say that indicators need a Coinranking plan with technical indicators or a preview left for today, and give what you have, such as the price and its change from `get_coin`. Don't retry.

## Steps

1. **Find the coin.** Call `search` for its UUID unless you know it. Bitcoin is `Qwsogvtv82FCd`, Ethereum is `razxDUgYGNAdQ`.
2. **Pick the timeframe.** Daily is the default: `timePeriod: 3m` with `interval: day`. Use `hour` with `7d` for "today" or short-term questions, `week` with `1y` or `3y` for the long term. Use the same one for every call.
3. **Get what was asked**, with `maxPoints` around 30; the summary covers every point either way:
   - `get_indicator` with `rsi`: momentum. The summary gives a signal (overbought at 70 or higher, oversold at 30 or lower).
   - `get_indicator` with `macd`: trend and momentum shifts.
   - `get_indicator` with `moving-averages`: where the price is against its averages.
   - `get_indicator` with `atr` or `supertrend`: volatility and trend direction.
   - `get_ohlcv` with the same interval and `limit: 60`: recent highs and lows, for support and resistance.
4. **Optional:** `show_price_chart` for the same coin and period, so the user sees the price next to the numbers.

For a full analysis without a specific question, use RSI, MACD, moving averages and candles.

## Answer

- Start with one line: price, timeframe and when the data was fetched.
- One short section per indicator: the latest value and what it shows in plain words, for example "RSI 27: oversold on the daily chart, as it has been for most of the month".
- **Levels:** recent highs and lows from the candles, named as levels the price reacted to, not as targets.
- **Summary:** two or three lines on where the indicators agree or differ.

Indicators describe the past. Don't predict prices, give targets, or tell the user to buy, sell or hold. End with one line saying this is market data, not financial advice.
