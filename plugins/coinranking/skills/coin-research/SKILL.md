---
name: coin-research
description: >-
  Use when the user wants to know about one coin: "tell me about Solana", "what is
  PEPE", "is this coin legit", "how has XRP done this year", "compare ADA and DOT".
  Builds a factual profile from live Coinranking data: price, market cap, rank,
  supply, all-time high, price history with a chart, category and links.
when_to_use: >-
  For example "research Chainlink", "what is the Bitcoin price and how did it move
  this year", "give me an overview of SUI", "compare Solana and Avalanche".
---

# Coin research

A factual profile of one coin, or a side-by-side of a few.

## If the tools are missing

This skill needs the Coinranking tools (`search`, `list_coins` and the others). If they aren't available, don't guess prices or use old numbers. Tell the user to add the Coinranking connector: in Claude under Settings > Connectors, or in Claude Code with `claude mcp add --transport http coinranking https://mcp.coinranking.com/mcp` and then `/mcp` to sign in. Then ask again.

## Steps

1. **Find the coin.** Call `search` with the name, symbol or contract address. Symbols aren't unique: pick the match with the highest market cap, and say which one you picked if there were several. If there's no clear match, ask.
2. **Details:** `get_coin` with the UUID. It gives price, market cap, volume, supply, all-time high, rank, description, tags and links.
3. **How it moved:** `show_price_chart` with the period the user asked about, or `1y` by default. It shows the user a chart and describes the low, high and turning points.
4. **Optional context:** `list_coins` with `tags` set to one of the coin's tags and `limit: 5`, to show where it ranks within its category.

For a comparison, do step 1 for each coin and then one `list_coins` call with all their `uuids` and the chosen `timePeriod`, instead of `get_coin` for each.

## Answer

- **What it is:** one or two sentences from the description and tags.
- **Numbers:** price, market cap and rank, 24h volume, supply (circulating and max), all-time high and how far below it the price is.
- **How it moved:** the chart plus a short description of the period.
- **Links:** website and other links from `get_coin`.

When the user asks whether a coin is "legit" or "a good buy", give facts that help them judge (age, market cap, volume, how far from its high, whether it has a website and links), say plainly that you can't vouch for it, and don't recommend buying or selling.

Each call counts as one API request on the user's plan; this research takes three or four.
