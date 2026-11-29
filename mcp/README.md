# MCP Registry entry

[`server.json`](server.json) describes the Agilis Advertising MCP server for the
[official MCP Registry](https://registry.modelcontextprotocol.io), under the name `dating.agilis/ads`.

The server is remote: clients connect to `https://ads.agilis.dating/api/mcp` over Streamable HTTP.
They sign in with an Ad Portal account, or send an API key (Test or Live) in the optional
`x-api-key` header. This file contains no key.

Setup steps for each client: <https://www.agilis.dating/business/developers/mcp>

## Version

`version` is the version of the MCP interface: the tools, their inputs and descriptions,
the permissions, the transport and the sign-in. It rises only when one of those changes,
and it always matches the version in the server card at
<https://ads.agilis.dating/.well-known/mcp/server-card.json>.

## Releases

Every pull request that changes this folder validates `server.json`.

A release is made by pushing a tag `mcp-v<version>` (for example `mcp-v1.0.0`) on a commit on
`main`. The tag must match `version` in `server.json`. A published version cannot be changed,
so an updated entry is published under a new version.
