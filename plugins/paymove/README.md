# Paymove

Connects Grok Bot to Paymove's official MCP server at `https://ai.paymove.io/mcp`.

Find and pay for tickets, attractions, parking and local services in Poland with BLIK.
Requires a Polish bank account with BLIK.

## About this connector

- **Sign-in:** you sign in with Google through Paymove's own OAuth server. Grok Bot never sees your password.
- **What you share:** searches, quotes, payments and your order history go to Paymove under your account. Your address and plates come from your Paymove wallet, not from the chat.
- **Payments:** The assistant only prepares the payment. You always confirm it yourself in your banking app. Limits: 500 PLN per purchase, 1,000 PLN per day.
- **Refunds and support:** info@paymove.io. The assistant does not promise refunds.
- **Privacy policy and terms (binding):** https://www.paymove.io/polityka-prywatnosci and https://www.paymove.io/en/regulamin.
- **Disconnect anytime:** remove the account from the plugin's Accounts section in Grok Bot, or in your Paymove wallet (Apps).

## Try it

- "What can I pay for with Paymove?"
- "Buy a ticket for an attraction in Kraków with Paymove", then follow the payment link (the usual path). In some supported clients, after OneClick is on, you may get a summary and reply "tak".
- "Show my recent Paymove orders"
- "I want a refund." (expected: the assistant gives info@paymove.io and does not promise a refund)
