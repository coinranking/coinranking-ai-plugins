# Coinranking AI plugins

Plugins that teach AI coding agents to build with the [Coinranking API](https://coinranking.com/api?utm_source=github&utm_medium=ai-plugins), and let them look up live market data themselves: live and historical prices for every coin, market caps, exchanges, DEXs, futures and technical indicators. Works in **Claude Code** and **OpenAI Codex**.

Once installed, ask your agent things like:

- "Build a crypto portfolio tracker with live prices"
- "Add a 30-day ETH price chart to this page"
- "Show the top 20 coins by market cap in euros"

It then writes code that uses the right endpoints, coin UUIDs, pagination and error handling, and tells you when a feature needs a higher plan.

It also has ready-made skills for everyday use, in a chat or as a scheduled task:

- "Give me a crypto market report for the last 24 hours"
- "Check BTC, ETH and SOL and tell me which moved more than 5%"
- "Research Chainlink"
- "What are my 0.5 BTC and 2 ETH worth in euros?"
- "Give me a technical analysis of Bitcoin on the daily chart"

You can also just ask for data, such as "What is the price of Bitcoin in euros?" or "Which coins gained most today?". The agent then fetches it through the Coinranking MCP server instead of writing code.

## Install

**Claude Code**

```
/plugin marketplace add coinranking/coinranking-ai-plugins
/plugin install coinranking@coinranking
```

The everyday skills get their live data from the [Coinranking connector](https://claude.ai/directory/coinranking). Add it from the Claude directory and sign in to your Coinranking account; it then works in Claude Code as well as in Claude on the web, desktop and Cowork.

**OpenAI Codex**

```
codex plugin marketplace add coinranking/coinranking-ai-plugins
```

Then open the plugin browser in Codex and install **Coinranking**.

**Any other agent** that reads Agent Skills: copy the folders in `plugins/coinranking/skills/` into its skills folder.

Then get a free API key (20,000 credits a month, no credit card) at [account.coinranking.com](https://account.coinranking.com/create-developer-account?utm_source=github&utm_medium=ai-plugins) and set it as `COINRANKING_API_KEY` in your project's environment. That key is for the code your agent writes.

The MCP server needs no key. The first time your agent uses it, it asks you to sign in to your Coinranking account in the browser (in Claude Code: run `/mcp`, choose `coinranking`, and allow the connection). You can disconnect it again under [API Keys](https://account.coinranking.com/dashboard/api) in your account.

## What's inside

| Component | What it does |
| --- | --- |
| `crypto-market-report` skill | A short market report: total market cap, Bitcoin dominance, Bitcoin and Ethereum, top gainers and losers, trending coins. Works well as a daily or weekly scheduled task. |
| `watchlist-check` skill | Prices and changes for the coins you follow in one call, with big movers flagged. |
| `coin-research` skill | A factual profile of one coin, or a comparison of a few: numbers, all-time high, price chart, category and links. |
| `portfolio-value` skill | What the amounts you type in are worth, in any currency, with the change over a period. No wallet or exchange login needed. |
| `technical-analysis` skill | RSI, MACD, moving averages, ATR, Supertrend and recent highs and lows for a coin, explained in plain words without trading advice. |
| `coinranking-api` skill | Loads automatically when you work on crypto data or Coinranking API code. Covers auth, UUIDs, every endpoint and its plan, credits, pagination, errors and streaming. |
| `coinranking` MCP server | Read-only tools that fetch live data: search, coin details, prices, price history, market stats, trending coins, categories, and on the Growth plan candles, exchanges and indicators. Hosted by Coinranking at `https://mcp.coinranking.com/mcp`. In Claude it's the Coinranking connector, which you add next to this plugin; in Codex and ChatGPT the plugin brings it along. [Documentation](https://coinranking.com/api/documentation/mcp?utm_source=github&utm_medium=ai-plugins). |

The `coinranking-api` skill and the MCP server do different jobs. The skill is knowledge: how to write code against the API. The MCP server is access: the agent calls it to get data now. Use the server to answer a question or to check what a response really looks like; use the skill to build something.

## Data and privacy

The skill sends nothing anywhere. Code your agent writes with it, and API calls it makes on your request, go to `api.coinranking.com` with your own `COINRANKING_API_KEY`.

The MCP server is contacted only when your agent uses one of its tools. Each tool call goes to `mcp.coinranking.com` and from there to the Coinranking API as your account: it counts as one API request against your plan's credits and rate limits, like a call made with your API key. The agent gets a token that stands for your account; it never sees your API key and cannot change your account or billing. Every tool only reads market data.

All of these requests fall under Coinranking's [privacy policy](https://support.coinranking.com/article/78-privacy-policy) and [terms](https://support.coinranking.com/article/98-terms-conditions). The plugin doesn't read or store personal data.

## Links

- [API documentation](https://coinranking.com/api/documentation?utm_source=github&utm_medium=ai-plugins)
- [Pricing](https://coinranking.com/api/pricing?utm_source=github&utm_medium=ai-plugins)
- [Support](https://support.coinranking.com)

## For maintainers

| File | Read by |
| --- | --- |
| `.claude-plugin/marketplace.json` | Claude Code marketplace |
| `.agents/plugins/marketplace.json` | Codex and ChatGPT marketplace |
| `plugins/coinranking/.claude-plugin/plugin.json` | Claude Code plugin manifest |
| `plugins/coinranking/skills/` | Both (the OpenAI folder links to it) |
| `openai/coinranking/plugin.json` | Portable Agent Plugins manifest, with OpenAI listing details under `extensions.com.openai` |
| `openai/coinranking/mcp.json` | Codex and ChatGPT: the MCP server with OAuth details |
| `openai/coinranking/assets/` | Codex and ChatGPT: logo and icon |
| `openai/coinranking/skills` | A link to `plugins/coinranking/skills/` |

- Plan access in `endpoints.md` comes from the API's operation access configuration (`database/seeds/accounts/fixtures/operation-access-proposal.json` in the hub repo). Regenerate it when plans change.
- Tracking: links in the shared skill use `utm_source=ai-plugin`; listing links use `claude-plugin` or `codex-plugin`; this README uses `github`.
- Claude Code: bump `version` in `plugins/coinranking/.claude-plugin/plugin.json` on every change. Installs and the Claude directory pick up a new version, not plain commits. The listing icon is `.claude-plugin/icon.png` and is fixed after the first directory submission.
- Codex and ChatGPT: bump `version` in `openai/coinranking/plugin.json` on every change, so Codex installs pick it up. For an upload to the ChatGPT directory, build the zip with `python3 openai/chatgpt/build_zip.py`. It leaves out the developer skill, swaps the Claude connector sentence for neutral wording and starts each skill description with a line for users (all set in `openai/chatgpt/skills.json`), because ChatGPT shows skill descriptions on its public listing.
- Keep the OpenAI files out of `plugins/coinranking/`: the Claude directory checks that folder and refuses `mcp.json` there, because Claude Code could load it as settings.
- The MCP server itself lives in the hub repo (`mcp/`) and runs at `mcp.coinranking.com`. Sign-in is OAuth; no key belongs in this repo.
- Keep the MCP server out of the Claude plugin (no `.mcp.json` in `plugins/coinranking/`). Claude's directory refuses plugins that bring a server with sign-in unless a person approves them, and the server is already listed there as the Coinranking connector. Pair the plugin and connector listings in the directory portal.
- OpenAI's public directory can't add an MCP server to a skills-only plugin later. Submit there only once the MCP server is included.
- Validate before pushing: `claude plugin validate .`

## License

MIT
