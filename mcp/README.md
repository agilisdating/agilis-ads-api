# MCP Registry entry

[`server.json`](server.json) describes the Agilis Advertising MCP server for the
[official MCP Registry](https://registry.modelcontextprotocol.io), under the name `dating.agilis/ads`.

The server is remote: clients connect to `https://ads.agilis.dating/api/mcp` over Streamable HTTP.
They sign in with an Ad Portal account, or send an API key (Test or Live) in the optional
`x-api-key` header. This file contains no key.

Setup steps for each client: <https://www.agilis.dating/business/developers/mcp>

## Version

`version` is the version of the MCP server, and it always matches the version in the server card at
<https://ads.agilis.dating/.well-known/mcp/server-card.json>.

- **Minor or major** (for example 1.0.0 → 1.1.0, or 2.0.0): only when the server's tools change,
  such as a tool added, removed or renamed, or a tool's inputs or behaviour changed.
- **Patch** (for example 1.0.0 → 1.0.1): a wording or link fix to the title, description or links,
  with the tools unchanged.

Either way the new version is raised in `server.json` here and in the API index (`apis.yml`)
together, then published with a new `mcp-v<version>` tag (see Releases). The
[Public facts check](../.github/workflows/consistency.yml) fails while `server.json` and the live
server card report different versions.

## Releases

Every pull request that changes this folder validates `server.json`.

A release is made by pushing a tag `mcp-v<version>` (for example `mcp-v1.0.0`) on a commit on
`main`. The tag must match `version` in `server.json`. A published version cannot be changed,
so an updated entry is published under a new version.
