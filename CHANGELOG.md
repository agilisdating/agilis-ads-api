# Changelog

Changes to these examples. Changes to the API itself are announced in the [API reference](https://ads.agilis.dating/api-doc).

## Unreleased

- The MCP Registry entry (`mcp/server.json`) is version 1.2.0, matching the MCP server: `list_offers` returns up to 20 Offers when no limit is given, and some tool descriptions are reworded.
- The MCP Registry entry (`mcp/server.json`) is version 1.1.0, matching the MCP server, which added the `add_test_funds` tool.
- The contract copy in [openapi/](openapi) and the Postman collection are refreshed: they include `POST /balance/test-funds`. The OpenAPI ruleset accepts `add` as an operationId verb (`addTestFunds`).
- Added: add test funds to your Test balance (`POST /balance/test-funds`, MCP `add_test_funds`). The Agent Skills use it when a Test Offer or Event is refused for a low Test balance (`E3`), and never in Live mode.
- Agent Skills for AI assistants: try the API in Test mode, create an Offer, publish an Event, read results and handle webhooks: [skills](skills). The Public facts check now checks them too.
- A check that the public descriptions agree (the API index, the MCP server card, the MCP Registry entry and the seven SDK READMEs): [tools/check_consistency.py](tools/check_consistency.py).
- [mcp/README.md](mcp/README.md) sets out when the MCP server's version gets a patch, minor or major bump.
- Links to the developer hub, the SDKs page and the MCP page.

- The request example for every endpoint of the API reference, for each official SDK (Node.js, Python, PHP, C#, Java, Go and Ruby), checked in CI against each SDK: [examples/sdk](examples/sdk).
- How to connect an AI assistant to the Agilis MCP server: [docs/mcp.md](docs/mcp.md).
- The MCP server's address is `https://ads.agilis.dating/api/mcp`.
- MCP write tools for Test keys: create and manage Test Offers and Events from your assistant.
- Webhook signature checks in Node.js, Python, PHP, C#, Java, Go and Ruby: [examples/webhooks](examples/webhooks).
- The OpenAPI ruleset knows the Webhooks operations, and the AsyncAPI description of the webhook messages is validated.

## 2026-11-11

- First release:
  - curl, Python, Node.js and PHP examples for listing Offers and Events, creating a Test Offer with an image, and reading an Offer's results;
  - a Postman collection and Test environment generated from the OpenAPI description;
  - notes on errors, rate limits and retries.
