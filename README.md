# Coinranking AI plugins

Plugins that teach AI coding agents to build with the [Coinranking API](https://coinranking.com/api?utm_source=github&utm_medium=ai-plugins): live and historical prices for every coin, market caps, exchanges, DEXs, futures and technical indicators. Works in **Claude Code** and **OpenAI Codex**.

Once installed, ask your agent things like:

- "Build a crypto portfolio tracker with live prices"
- "Add a 30-day ETH price chart to this page"
- "Show the top 20 coins by market cap in euros"

It then writes code that uses the right endpoints, coin UUIDs, pagination and error handling, and tells you when a feature needs a higher plan.

## Install

**Claude Code**

```
/plugin marketplace add coinranking/coinranking-ai-plugins
/plugin install coinranking@coinranking
```

**OpenAI Codex**

```
codex plugin marketplace add coinranking/coinranking-ai-plugins
```

Then open the plugin browser in Codex and install **Coinranking API**.

**Any other agent** that reads Agent Skills: copy `plugins/coinranking/skills/coinranking-api/` into its skills folder.

Then get a free API key (20,000 credits a month, no credit card) at [account.coinranking.com](https://account.coinranking.com/create-developer-account?utm_source=github&utm_medium=ai-plugins) and set it as `COINRANKING_API_KEY` in your project's environment.

## What's inside

| Component | What it does |
| --- | --- |
| `coinranking-api` skill | Loads automatically when you work on crypto data or Coinranking API code. Covers auth, UUIDs, every endpoint and its plan, credits, pagination, errors and streaming. |

A Coinranking MCP server, so the agent can also fetch live data directly, is planned for a later version of this plugin.

## Data and privacy

The plugin itself sends nothing anywhere. Code your agent writes with it, and API calls it makes on your request, go to `api.coinranking.com` with your own `COINRANKING_API_KEY`. Those requests fall under Coinranking's [privacy policy](https://support.coinranking.com/article/78-privacy-policy) and [terms](https://support.coinranking.com/article/98-terms-conditions). The plugin doesn't read or store personal data.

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
| `plugins/coinranking/plugin.json` | Portable Agent Plugins manifest, with OpenAI listing details under `extensions.com.openai` |
| `plugins/coinranking/skills/` | Both |

- Plan access in `endpoints.md` comes from the API's operation access configuration (`database/seeds/accounts/fixtures/operation-access-proposal.json` in the hub repo). Regenerate it when plans change.
- Tracking: links in the shared skill use `utm_source=ai-plugin`; listing links use `claude-plugin` or `codex-plugin`; this README uses `github`.
- Claude Code: bump `version` in `plugins/coinranking/.claude-plugin/plugin.json` on every change. Installs and the Claude directory pick up a new version, not plain commits. The listing icon is `.claude-plugin/icon.png` and is fixed after the first directory submission.
- Codex: bump `version` in `plugins/coinranking/plugin.json` on every change, so Codex installs pick it up.
- OpenAI's public directory can't add an MCP server to a skills-only plugin later. Submit there only once the MCP server is included.
- Validate before pushing: `claude plugin validate .`

## License

MIT
