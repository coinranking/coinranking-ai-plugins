# Coinranking plugin for Claude Code

Teaches Claude Code to build with the [Coinranking API](https://coinranking.com/api?utm_source=github&utm_medium=claude-plugin): live and historical prices for every coin, market caps, exchanges, DEXs, futures and technical indicators.

Once installed, ask Claude things like:

- "Build a crypto portfolio tracker with live prices"
- "Add a 30-day ETH price chart to this page"
- "Show the top 20 coins by market cap in euros"

Claude then writes code that uses the right endpoints, coin UUIDs, pagination and error handling, and tells you when a feature needs a higher plan.

## Install

In Claude Code:

```
/plugin marketplace add coinranking/coinranking-claude-plugin
/plugin install coinranking@coinranking
```

Then get a free API key (20,000 credits a month, no credit card) at [account.coinranking.com](https://account.coinranking.com/create-developer-account?utm_source=github&utm_medium=claude-plugin) and set it as `COINRANKING_API_KEY` in your project's environment.

## What's inside

| Component | What it does |
| --- | --- |
| `coinranking-api` skill | Loads automatically when you work on crypto data or Coinranking API code. Covers auth, UUIDs, every endpoint and its plan, credits, pagination, errors and streaming. |

A Coinranking MCP server, so Claude can also fetch live data in chat, is planned for a later version of this plugin. Installed copies pick it up on update.

## Links

- [API documentation](https://coinranking.com/api/documentation?utm_source=github&utm_medium=claude-plugin)
- [Pricing](https://coinranking.com/api/pricing?utm_source=github&utm_medium=claude-plugin)
- [Support](https://support.coinranking.com)

## For maintainers

- Plan access in `endpoints.md` comes from the API's operation access configuration (`database/seeds/accounts/fixtures/operation-access-proposal.json` in the hub repo). Regenerate it when plans change.
- All links in the skill carry `utm_source=claude-plugin` so signups show up in the API site's GA4. Links in this README use `utm_source=github`.
- `plugin.json` sets no `version`, so every commit to the default branch is a new version and installs update automatically.
- Validate before pushing: `claude plugin validate .`

## License

MIT
