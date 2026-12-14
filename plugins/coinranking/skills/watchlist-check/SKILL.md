---
name: watchlist-check
description: >-
  Use when the user wants to check a list of coins they follow, hold or watch: "how
  are my coins doing", "check my watchlist", "update on BTC, ETH and SOL", "did any
  of my coins move more than 10%", including as a scheduled task. Gets live prices
  and changes for all of them in one Coinranking call and flags big movers.
when_to_use: >-
  For example "check BTC, ETH, SOL and LINK", "how did my portfolio coins do this
  week", "tell me every morning if one of my coins moved more than 5%".
---

# Watchlist check

Live price and change for a list of coins, with the big movers called out.

## If the tools are missing

This skill needs the Coinranking tools (`search`, `list_coins` and the others). If they aren't available, don't guess prices or use old numbers. Tell the user to add the Coinranking connector: in Claude under Settings > Connectors, or in Claude Code with `claude mcp add --transport http coinranking https://mcp.coinranking.com/mcp` and then `/mcp` to sign in. Then ask again.

## Steps

1. **Get the coins.** Use the coins the user named. If they said "my coins" without naming them, ask once, and suggest they put the list in the prompt (or in a scheduled task) so you don't have to ask again.
2. **Find their UUIDs.** Symbols aren't unique, so call `search` for each coin you don't know yet and pick the match with the highest market cap unless the user meant another. Bitcoin is `Qwsogvtv82FCd`, Ethereum is `razxDUgYGNAdQ`.
3. **One call for all of them:** `list_coins` with `uuids` and the period the user asked about (default `24h`). This is one API request however many coins there are.
4. **Optional:** if one coin moved a lot and the user wants detail, call `show_price_chart` for that coin.

## Answer

- A table: coin, price, change over the period, rank.
- Sort by change, biggest move first, or keep the user's order if they gave one on purpose.
- Flag coins that moved more than the user's threshold. Without a threshold, flag moves above 10% in 24h or 20% in 7d.
- If the user gave amounts they hold, show the value per coin and in total. Only use amounts the user gave; don't ask for them.

Stick to the data. Don't tell the user to buy, sell or hold.

## As a scheduled task

For a daily or weekly check, suggest a scheduled task in Claude with the coins and threshold in its prompt, for example "Check BTC, ETH, SOL and LINK for the last 24 hours and tell me which moved more than 5%". Note that this checks at set times; it can't alert the moment a price crosses a level.
