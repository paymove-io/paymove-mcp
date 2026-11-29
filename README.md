<div align="center">

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/logo-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/logo-light.svg" />
  <img alt="Paymove" src="./assets/paymove-logo.png" width="320" />
</picture>

<br />
<br />

**Official Model Context Protocol (MCP) server for [Paymove](https://paymove.io)**

Buy tickets, parking and local services in Poland from an AI assistant.

<br />

[**English**](./README.md) &nbsp;·&nbsp; [**Polski**](./README.pl.md)

</div>

<br />

---

<br />

## Paymove Wallet for AI assistants

Buy tickets, parking and local services in Poland, right in the chat. The assistant prepares the payment, you confirm it in your banking app.

- **Server:** `https://ai.paymove.io/mcp`
- **Sign-in:** Google, on Paymove's own page. No API key. The client registers itself.
- **Payments:** The assistant only prepares the payment. You always confirm it yourself in your banking app. Limits: 500 PLN per purchase, 1,000 PLN per day.
- **Your data:** address and plates come from your Paymove wallet, not from the chat.
- **Disconnect:** in your client's settings, or in your Paymove wallet under Apps.

### Quick Start

**MCP Endpoint:** `https://ai.paymove.io/mcp` *(Streamable HTTP, sign-in with Google)*

**Cursor (`~/.cursor/mcp.json`):**

```json
{
  "mcpServers": {
    "paymove": {
      "url": "https://ai.paymove.io/mcp"
    }
  }
}
```

**Claude Code:**

```bash
claude mcp add --transport http paymove https://ai.paymove.io/mcp
```

Your client opens the Google sign-in when you first connect. Leave Client ID, Client secret and headers empty.

**Set it up in your assistant:** [Grok Bot, Cursor, Claude, Claude Code, ChatGPT, VS Code and other MCP clients](./docs/clients.md).

The catalog package (plugin manifest, MCP config, README and logo) is in [`plugins/paymove/`](./plugins/paymove/). It contains no server code.

Privacy policy: https://www.paymove.io/polityka-prywatnosci · Terms (in Polish): https://www.paymove.io/en/regulamin · Support: info@paymove.io
