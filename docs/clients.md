# Connect Paymove to your AI assistant

This guide covers the **Paymove Wallet for AI assistants**: `https://ai.paymove.io/mcp`. You sign in with Google. You need no API key.

Polish version: [`clients.pl.md`](./clients.pl.md). For the Partner API MCP (`api.paymove.io`, with an API key), see [Partner API MCP](#partner-api-mcp-with-an-api-key) at the end.

## What you need

| | |
| :--- | :--- |
| Server URL | `https://ai.paymove.io/mcp` |
| Transport | Streamable HTTP |
| Sign-in | OAuth with Google, on Paymove's own page. The client registers itself. Leave Client ID, Client secret and headers empty. |
| Payments | The assistant only prepares the payment. You always confirm it yourself in your banking app. Limits: 500 PLN per purchase, 1,000 PLN per day. |

After you connect, try: "What can I pay for with Paymove?"

The steps below follow each client's official docs (links in [Sources](#sources)). Menus change often. If a step looks different in your version, the server URL and the sign-in stay the same.

## Grok Bot

Once Paymove is listed in the catalog, open **Connect apps**, search for **Paymove** and choose **Add**. Until then, add it yourself:

1. In the desktop app, open **Connect apps** and choose **Add a custom connector** at the bottom.
2. Name: `Paymove`. Type: **Remote HTTPS**. Server URL: `https://ai.paymove.io/mcp`. Leave HTTP headers and OAuth Client ID empty.
3. Choose **Add plugin**.
4. Open Paymove in **Connect apps** and choose **Authenticate**. Sign in with Google and allow access.
5. In a chat, type `@Paymove` to use it.

You can also ask your Bot: "Add this MCP server: https://ai.paymove.io/mcp".

## Cursor

1. Open `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project) and add:

   ```json
   {
     "mcpServers": {
       "paymove": {
         "url": "https://ai.paymove.io/mcp"
       }
     }
   }
   ```

2. Save. In Cursor's MCP settings, Paymove asks you to sign in. Sign in with Google and allow access.

Do not add an `auth` block. Paymove supports dynamic client registration.

## Claude (claude.ai, Claude Desktop, mobile)

A connector you add once in your Claude account works on the web, in Claude Desktop and in the mobile apps.

**Free, Pro and Max (individual plans):**

1. Open **Customize > Connectors**.
2. Choose **+ Add**, then **Add custom connector**.
3. Name: `Paymove`. URL: `https://ai.paymove.io/mcp`. Choose **Continue**.
4. Keep the detected sign-in settings. Under **OAuth client**, keep **Use Claude's published identity** or **Register automatically**. Choose **Add**.
5. Choose **Connect**, sign in with Google and allow access.

Free plans can add one custom connector.

**Team and Enterprise:**

1. An owner opens **Organization settings > Connectors**, chooses **Add**, hovers over **Custom** and selects **Web**, enters the name `Paymove` and the URL `https://ai.paymove.io/mcp`, and chooses **Add**.
2. Each person then opens **Customize > Connectors**, finds Paymove and chooses **Connect** to sign in with Google.

## Claude Code

```bash
claude mcp add --transport http paymove https://ai.paymove.io/mcp
```

Then run `/mcp` in Claude Code, select `paymove` and choose **Authenticate**. You can also sign in from the shell with `claude mcp login paymove`.

## ChatGPT

Use ChatGPT on the web. Custom MCP servers with full MCP support, including write actions such as payments, are available on ChatGPT Business and Enterprise/Edu. In a Business workspace only admins and owners can add them. Pro can connect custom MCP servers with read/fetch permissions only, so it cannot pay. OpenAI does not list Plus or Free.

1. Open **Plugins**, select the plus button, then **Add custom MCP server**.
2. Name: `Paymove`. Under **Connection**, Server URL: `https://ai.paymove.io/mcp`.
3. Authentication: **OAuth**.
4. Read the risk warning, select **I understand and want to continue**, then **Create as a plugin**.
5. Install the plugin. In a chat, type `@` and select Paymove. Sign in with Google when asked.

Your workspace settings may block custom MCP servers. ChatGPT asks you to confirm actions that are not read-only.

## VS Code (GitHub Copilot)

1. With Copilot selected, run **Chat: Open Customizations** and select **MCP Servers**.
2. Select **Add Server**, choose **HTTP** and enter `https://ai.paymove.io/mcp`.
3. Server ID: `paymove`. Select **Global > Copilot Global**.
4. Choose **Authenticate** when asked, sign in with Google and allow access.

The same server in a file (`~/.copilot/mcp-config.json`, or `.mcp.json` at the workspace root):

```json
{
  "mcpServers": {
    "paymove": {
      "type": "http",
      "url": "https://ai.paymove.io/mcp",
      "tools": ["*"]
    }
  }
}
```

## Other MCP clients

Any client that supports remote MCP servers with OAuth can connect:

- URL `https://ai.paymove.io/mcp`, Streamable HTTP.
- OAuth 2.1, authorization code with PKCE (`S256`). Metadata: `https://ai.paymove.io/.well-known/oauth-protected-resource` and `https://ai.paymove.io/.well-known/oauth-authorization-server`.
- Dynamic client registration (`https://ai.paymove.io/oauth/register`) or a Client ID Metadata Document. Scopes: `payments`, `offline_access`.
- Redirect URLs must use `https`, or `http` on `localhost` or `127.0.0.1`.

A client that only runs local (stdio) servers can use [`mcp-remote`](https://github.com/geelen/mcp-remote) as a bridge. It opens the sign-in in your browser:

```json
{
  "mcpServers": {
    "paymove": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://ai.paymove.io/mcp"]
    }
  }
}
```

A client that supports neither remote MCP with OAuth nor `mcp-remote` cannot use the wallet. There is no API key for it.

## Disconnect

Remove Paymove in your client's connector or MCP settings, or in your Paymove wallet under **Apps**.

## Partner API MCP (with an API key)

The Partner API MCP is a different server: `https://api.paymove.io/api/mcp`. Without a key it offers the public purchase tools. With `X-API-KEY` it adds the partner tools. Details are in the [README](../README.md#partner-api-mcp).

| Client | How to send the key |
| :--- | :--- |
| Cursor | `"headers": { "X-API-KEY": "${env:PAYMOVE_API_KEY}" }` next to `url` in `mcp.json`, with the key in the `PAYMOVE_API_KEY` environment variable |
| Claude Code | `claude mcp add --transport http paymove https://api.paymove.io/api/mcp --header "X-API-KEY: YOUR_PAYMOVE_API_KEY"` |
| VS Code | `"headers": { "X-API-KEY": "YOUR_PAYMOVE_API_KEY" }` next to `url` in the server entry |
| Grok Bot | **Add a custom connector**, Remote HTTPS, HTTP header `X-API-KEY` |
| ChatGPT | The custom MCP form offers OAuth or no authentication, so only the public tools (no key) work. Plan limits from the [ChatGPT](#chatgpt) section apply |

Keep the key out of shared files and out of the chat.

## Sources

- Grok Bot: https://docs.x.ai/grok-bot/computer-and-apps
- Cursor: https://cursor.com/docs/mcp
- Claude connectors: https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp and https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities
- Claude Code: https://code.claude.com/docs/en/mcp
- ChatGPT: https://developers.openai.com/api/docs/guides/custom-mcp-server and https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- VS Code: https://code.visualstudio.com/docs/agent-customization/mcp-servers/ and https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- mcp-remote: https://github.com/geelen/mcp-remote

Checked on 29 November 2026.
