<div align="center">

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/logo-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/logo-light.svg" />
  <img alt="Paymove" src="./assets/paymove-logo.png" width="320" />
</picture>

<br />
<br />

**Oficjalny serwer Model Context Protocol (MCP) dla [Paymove](https://paymove.io)**

Kupuj bilety, parkingi i lokalne usługi w Polsce przez asystenta AI.

<br />

[**English**](./README.md) &nbsp;·&nbsp; [**Polski**](./README.pl.md)

</div>

<br />

---

<br />

## Portfel Paymove dla asystentów AI

Kupuj bilety, parkingi i lokalne usługi w Polsce prosto w czacie. Asystent przygotowuje płatność, a Ty potwierdzasz ją w aplikacji bankowej.

- **Serwer:** `https://ai.paymove.io/mcp`
- **Logowanie:** Google, na stronie Paymove. Bez klucza API. Klient rejestruje się sam.
- **Płatności:** Asystent tylko przygotowuje płatność. Zawsze potwierdzasz ją sam w aplikacji bankowej. Limity: 500 PLN za zakup, 1000 PLN dziennie.
- **Twoje dane:** adres i tablice rejestracyjne pochodzą z Twojego portfela Paymove, nie z czatu.
- **Odłączanie:** w ustawieniach klienta albo w portfelu Paymove, w sekcji aplikacji.

### Szybki start

**Adres serwera MCP:** `https://ai.paymove.io/mcp` *(Streamable HTTP, logowanie przez Google)*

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

Przy pierwszym połączeniu klient otworzy logowanie przez Google. Client ID, Client secret i nagłówki zostaw puste.

**Jak podłączyć w swoim asystencie:** [Grok Bot, Cursor, Claude, Claude Code, ChatGPT, VS Code i inne klienty MCP](./docs/clients.pl.md).

Paczka katalogowa (manifest pluginu, konfiguracja MCP, README i logo) jest w [`plugins/paymove/`](./plugins/paymove/). Nie zawiera kodu serwera.

Polityka prywatności: https://www.paymove.io/polityka-prywatnosci · Regulamin: https://www.paymove.io/regulamin · Wsparcie: info@paymove.io
