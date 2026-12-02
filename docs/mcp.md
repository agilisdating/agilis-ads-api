# Connect an AI assistant with MCP

The Agilis MCP server lets an AI assistant, such as Claude or ChatGPT, manage your organisation's Offers and Events and report on their results: categories, interests, price estimates, your Offers and Events, their results, your balance and invoices, and webhooks.

- **Address:** `https://ads.agilis.dating/api/mcp` (Streamable HTTP).
- **Sign-in:** with your Ad Portal account (OAuth), recommended. Or an API key, for a tool that can't sign in.
- **Mode:** each connection works in one mode, Test or Live, never both. Test changes are never seen by members and never charged. **Live changes are real:** members see them, and creating an Offer or publishing an Event is paid from your own balance, within your organisation's spending limits. Start in Test.
- **No payments:** no tool takes a card payment or tops up a Live balance. Live top-ups are made in the Ad Portal. In Test mode, `add_test_funds` adds free test funds to your Test balance.

## 1. Sign in with your Ad Portal account (recommended)

You choose what the assistant can do (View only, or View, create and manage) and the mode, and you can see and disconnect every connection in the Ad Portal under **AI assistants › Connected apps**. Disconnecting stops it straight away.

### Claude (checked 28 November 2026)

1. Settings › Connectors › Add custom connector.
2. Paste the address, then Add.
3. Select Connect and sign in to the Ad Portal.
4. Choose what Claude can do, and Test or Live, then Allow.

### ChatGPT (checked 28 November 2026)

1. Plugins › Add › Add custom MCP server.
2. Paste the address and choose OAuth.
3. Create, then sign in to the Ad Portal.
4. Choose what ChatGPT can do, and Test or Live, then Allow.

On chatgpt.com in a browser. What your plan allows is set by OpenAI.

### A safe first session

1. Connect in **Test** mode and ask: *"What's my balance?"*
2. *"Estimate the price of a 7-day Offer for members within 5 km."*
3. *"Create a test Offer for 10% off coffee this weekend."* Nothing is charged and members never see it.
4. *"Delete that test Offer."* Then connect in Live when you're ready.

## 2. Or use an API key

For a tool that can't sign in, send a key from the Ad Portal's API keys page in the `x-api-key` header, or as `Authorization: Bearer`. The key's own mode applies: a Test key works in Test, a Live key in Live. Keep the key in an environment variable, `AGILIS_API_KEY` in the examples below. Never paste it into a chat with your assistant or into a file you commit.

### Claude Code

Add this to `.mcp.json` in your project. Claude Code reads `AGILIS_API_KEY` from your environment:

```json
{
  "mcpServers": {
    "agilis-ads": {
      "type": "http",
      "url": "https://ads.agilis.dating/api/mcp",
      "headers": { "x-api-key": "${AGILIS_API_KEY}" }
    }
  }
}
```

### Cursor

Add this to `~/.cursor/mcp.json`, or `.cursor/mcp.json` in your project:

```json
{
  "mcpServers": {
    "agilis-ads": {
      "url": "https://ads.agilis.dating/api/mcp",
      "headers": { "x-api-key": "${env:AGILIS_API_KEY}" }
    }
  }
}
```

### VS Code

Add this to `.vscode/mcp.json`. VS Code asks for the key once and keeps it in its secure storage:

```json
{
  "inputs": [
    { "type": "promptString", "id": "agilis-api-key", "description": "Agilis API key (Test to start)", "password": true }
  ],
  "servers": {
    "agilis-ads": {
      "type": "http",
      "url": "https://ads.agilis.dating/api/mcp",
      "headers": { "x-api-key": "${input:agilis-api-key}" }
    }
  }
}
```

### Other clients

Use the Streamable HTTP transport and the address above. Sign in with OAuth if your client supports it; otherwise send your key in the `x-api-key` header from your client's secret store.

## Read tools

| Tool | What it returns |
|---|---|
| `get_balance` | Your balance in this connection's mode, and for an Org Admin the organisation's |
| `list_invoices` | Your invoices |
| `list_categories` | The Offer categories your organisation may use |
| `list_interests` | Member interests an Offer can be targeted at |
| `estimate_offer_price` | The price of an Offer before it is created; nothing is created or charged |
| `list_offers` | Your Offers, newest first, one page at a time |
| `get_offer` | One Offer in full |
| `get_offer_analytics` | One Offer's results over a period |
| `list_event_categories` | The Event categories shown in the app |
| `get_event_config` | Your Event listing fee and your balance |
| `list_events` | Your Events, one page at a time |
| `get_event` | One Event in full |
| `get_event_analytics` | One Event's results over a period |

## Change tools (if you allow them)

They act in the connection's own mode. With Test, nothing is charged and members never see the change. With Live, the change is real and a create or publish is paid from your balance. `dry_run` checks a change and its cost without making it.

| Tool | What it does |
|---|---|
| `create_offer` | Creates an Offer, paid from your balance |
| `pause_offer` | Pauses one of your Offers |
| `resume_offer` | Resumes a paused Offer |
| `delete_offer` | Deletes one of your Offers |
| `preview_event` | Checks an Event before publishing; nothing is published |
| `publish_event` | Publishes an Event, paid from your balance |
| `edit_event` | Changes details of one of your Events |
| `reschedule_event` | Moves an Event to new dates |
| `cancel_event` | Cancels one of your Events |
| `delete_event` | Deletes one of your Events |
| `add_test_funds` | Test mode only: adds free test funds to your own Test balance; nothing is charged |

## Webhook tools (Org Admins and Developers)

`list_webhook_endpoints`, `create_webhook_endpoint`, `update_webhook_endpoint`, `delete_webhook_endpoint`, `roll_webhook_secret`, `send_test_webhook`, `list_webhook_events` and `resend_webhook_event`.

Images are given as `image_url`: a public `https` address of a JPEG or PNG. The same image rules apply as for an upload. `create_offer` and `publish_event` accept an optional `idempotency_key`; reuse it to retry safely.

Each call counts towards the limit of 60 requests a minute, like a REST request. Full details are in the [API reference](https://www.agilis.dating/api-doc#mcpSection).
