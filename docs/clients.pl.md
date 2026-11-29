# Podłącz Paymove do swojego asystenta AI

Ten przewodnik dotyczy **Portfela Paymove dla asystentów AI**: `https://ai.paymove.io/mcp`. Logujesz się kontem Google. Klucz API nie jest potrzebny.

English version: [`clients.md`](./clients.md). Partner API MCP (`api.paymove.io`, z kluczem API) opisuje sekcja [Partner API MCP](#partner-api-mcp-z-kluczem-api) na końcu.

## Czego potrzebujesz

| | |
| :--- | :--- |
| Adres serwera | `https://ai.paymove.io/mcp` |
| Transport | Streamable HTTP |
| Logowanie | OAuth przez Google, na stronie Paymove. Klient rejestruje się sam. Pola Client ID, Client secret i nagłówki zostaw puste. |
| Płatności | Asystent tylko przygotowuje płatność. Zawsze potwierdzasz ją sam w aplikacji bankowej. Limity: 500 PLN za zakup, 1000 PLN dziennie. |

Po podłączeniu zapytaj: „Za co mogę zapłacić przez Paymove?”

Kroki poniżej pochodzą z oficjalnych dokumentacji klientów (linki w sekcji [Źródła](#źródła)). Menu często się zmieniają. Jeśli w Twojej wersji coś wygląda inaczej, adres serwera i logowanie zostają te same.

## Grok Bot

Gdy Paymove będzie w katalogu, otwórz **Connect apps**, wyszukaj **Paymove** i wybierz **Add**. Do tego czasu dodaj go sam:

1. W aplikacji na komputerze otwórz **Connect apps** i na dole wybierz **Add a custom connector**.
2. Name: `Paymove`. Type: **Remote HTTPS**. Server URL: `https://ai.paymove.io/mcp`. Pola HTTP headers i OAuth Client ID zostaw puste.
3. Wybierz **Add plugin**.
4. Otwórz Paymove w **Connect apps** i wybierz **Authenticate**. Zaloguj się przez Google i zezwól na dostęp.
5. W czacie wpisz `@Paymove`.

Możesz też napisać do swojego Bota: „Add this MCP server: https://ai.paymove.io/mcp”.

## Cursor

1. Otwórz `~/.cursor/mcp.json` (wszystkie projekty) albo `.cursor/mcp.json` (jeden projekt) i dodaj:

   ```json
   {
     "mcpServers": {
       "paymove": {
         "url": "https://ai.paymove.io/mcp"
       }
     }
   }
   ```

2. Zapisz. W ustawieniach MCP w Cursorze Paymove poprosi o logowanie. Zaloguj się przez Google i zezwól na dostęp.

Nie dodawaj bloku `auth`. Paymove obsługuje dynamiczną rejestrację klienta.

> **Jeszcze niepotwierdzone:** logowanie w aplikacji Cursor na komputerze używa przekierowania `cursor://`. Nie potwierdziliśmy jeszcze, że to logowanie działa z Paymove. Jeśli się nie uda, napisz do nas na info@paymove.io.

## Claude (claude.ai, Claude Desktop, aplikacja mobilna)

Konektor dodany raz na koncie Claude działa w przeglądarce, w Claude Desktop i w aplikacjach mobilnych.

1. Otwórz **Customize > Connectors**.
2. Wybierz **Add**, potem **Custom**, potem **Web**.
3. Nazwa: `Paymove`. URL: `https://ai.paymove.io/mcp`. Wybierz **Add**.
4. Wybierz **Connect**, zaloguj się przez Google i zezwól na dostęp.

Na darmowym planie można dodać jeden własny konektor. W planach Team i Enterprise konektor najpierw dodaje właściciel, a potem każdy łączy swoje konto.

## Claude Code

```bash
claude mcp add --transport http paymove https://ai.paymove.io/mcp
```

Potem w Claude Code wpisz `/mcp`, wybierz `paymove` i **Authenticate**. Możesz też zalogować się z terminala: `claude mcp login paymove`.

## ChatGPT

Użyj ChatGPT w przeglądarce.

1. Otwórz **Plugins**, wybierz plus, potem **Add custom MCP server**.
2. Nazwa: `Paymove`. W **Connection** jako Server URL wpisz `https://ai.paymove.io/mcp`.
3. Uwierzytelnianie: **OAuth**.
4. Przeczytaj ostrzeżenie, wybierz **I understand and want to continue**, potem **Create as a plugin**.
5. Zainstaluj plugin. W czacie wpisz `@` i wybierz Paymove. Gdy ChatGPT poprosi, zaloguj się przez Google.

Ustawienia workspace'u mogą blokować własne serwery MCP. ChatGPT prosi o potwierdzenie akcji, które nie są tylko odczytem.

## VS Code (GitHub Copilot)

1. Z wybranym Copilotem uruchom **Chat: Open Customizations** i wybierz **MCP Servers**.
2. Wybierz **Add Server**, potem **HTTP**, i wpisz `https://ai.paymove.io/mcp`.
3. Server ID: `paymove`. Wybierz **Global > Copilot Global**.
4. Gdy VS Code poprosi, wybierz **Authenticate**, zaloguj się przez Google i zezwól na dostęp.

Ten sam serwer w pliku (`~/.copilot/mcp-config.json` albo `.mcp.json` w katalogu głównym projektu):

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

## Inne klienty MCP

Podłączy się każdy klient, który obsługuje zdalne serwery MCP z OAuth:

- URL `https://ai.paymove.io/mcp`, Streamable HTTP.
- OAuth 2.1, kod autoryzacji z PKCE (`S256`). Metadane: `https://ai.paymove.io/.well-known/oauth-protected-resource` i `https://ai.paymove.io/.well-known/oauth-authorization-server`.
- Dynamiczna rejestracja klienta (`https://ai.paymove.io/oauth/register`) albo Client ID Metadata Document. Zakresy: `payments`, `offline_access`.
- Adresy powrotu muszą używać `https` albo `http` na `localhost` lub `127.0.0.1`.

Klient, który uruchamia tylko lokalne serwery (stdio), może użyć mostu [`mcp-remote`](https://github.com/geelen/mcp-remote). Logowanie otworzy się w przeglądarce:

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

Klient bez zdalnego MCP i bez OAuth nie podłączy portfela. Portfel nie ma klucza API.

## Odłączanie

Usuń Paymove w ustawieniach konektorów lub MCP w swoim kliencie albo w portfelu Paymove, w sekcji aplikacji.

## Partner API MCP (z kluczem API)

Partner API MCP to inny serwer: `https://api.paymove.io/api/mcp`. Bez klucza daje publiczne narzędzia zakupowe. Z nagłówkiem `X-API-KEY` dochodzą narzędzia partnerskie. Szczegóły są w [README](../README.pl.md#partner-api-mcp).

| Klient | Jak przekazać klucz |
| :--- | :--- |
| Cursor | `"headers": { "X-API-KEY": "YOUR_PAYMOVE_API_KEY" }` obok `url` w `mcp.json` |
| Claude Code | `claude mcp add --transport http paymove https://api.paymove.io/api/mcp --header "X-API-KEY: YOUR_PAYMOVE_API_KEY"` |
| VS Code | `"headers": { "X-API-KEY": "YOUR_PAYMOVE_API_KEY" }` obok `url` we wpisie serwera |
| Grok Bot | **Add a custom connector**, Remote HTTPS, nagłówek HTTP `X-API-KEY` |
| ChatGPT | Formularz własnego serwera MCP ma tylko OAuth albo brak uwierzytelniania, więc działają tylko publiczne narzędzia (bez klucza) |

Nie wpisuj klucza do współdzielonych plików ani do czatu.

## Źródła

- Grok Bot: https://docs.x.ai/grok-bot/computer-and-apps
- Cursor: https://cursor.com/docs/mcp
- Konektory Claude: https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp i https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities
- Claude Code: https://code.claude.com/docs/en/mcp
- ChatGPT: https://developers.openai.com/api/docs/guides/custom-mcp-server
- VS Code: https://code.visualstudio.com/docs/agent-customization/mcp-servers/ i https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- mcp-remote: https://github.com/geelen/mcp-remote

Sprawdzone 29 listopada 2026.
