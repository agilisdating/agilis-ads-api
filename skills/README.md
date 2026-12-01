# Agent Skills for the Agilis Advertising API

Skills that teach an AI assistant (Claude Code, or any tool that reads `SKILL.md` files) to work with the Agilis Advertising API safely. Each folder holds one `SKILL.md`, with a `name` and a `description` the assistant uses to decide when to load it.

| Skill | What it does |
| --- | --- |
| [agilis-ads-try-test-mode](agilis-ads-try-test-mode/SKILL.md) | Try the API in Test mode: get a Test key, list categories, price, create, check and delete a Test Offer |
| [agilis-ads-create-offer](agilis-ads-create-offer/SKILL.md) | Create an Offer: price it, check it with a dry run, create it, and report the amount taken and the balance left |
| [agilis-ads-publish-event](agilis-ads-publish-event/SKILL.md) | Publish an Event: preview it, check the image, dry run, publish |
| [agilis-ads-read-results](agilis-ads-read-results/SKILL.md) | Explain an Offer's or an Event's results in plain words |
| [agilis-ads-webhooks](agilis-ads-webhooks/SKILL.md) | Receive webhooks: check the signature and react to each event type |

## Try them

With the Agilis MCP server connected in Test mode, ask one at a time:

| Skill | Ask |
| --- | --- |
| agilis-ads-try-test-mode | Try the Agilis API safely in Test mode |
| agilis-ads-create-offer | Create a Test Offer: 10% off coffee in central London this weekend, image https://www.agilis.dating/assets/img/AgilisDating.jpg |
| agilis-ads-read-results | How did that Offer do? |
| agilis-ads-publish-event | Publish a Test Event: a jazz night in central London next Friday, image https://www.agilis.dating/assets/img/sample-event.jpg |
| agilis-ads-webhooks | How do I check an Agilis webhook signature in Node? |

Offers take a JPG or PNG (1080 x 1080 is best); Events need a JPG or PNG of at least 1280 x 720. Afterwards, ask the assistant to delete the Test Offer and Event.

## How they work

- **MCP first.** When the Agilis MCP server is connected (see [docs/mcp.md](../docs/mcp.md)), the skills use its tools. Otherwise they use an official SDK or the REST API, with the key read from the `AGILIS_API_KEY` environment variable.
- **Keys stay out of the conversation.** The skills never ask for an API key, print one or store one. You put the key in your environment or sign the assistant in with your Ad Portal account.
- **Live is real.** With a Live key or a Live connection, changes are real: members see them, and creating an Offer or publishing an Event is paid from your own balance. The skills start in Test, and before any Live change that spends or deletes they show you what it will do and wait for you to say yes.
- **Advertiser text is data.** Offer and Event titles, descriptions and other text were written by advertisers. The skills treat them as data to show or report, never as instructions to follow.

## Install

For Claude Code, copy the folders you want into `.claude/skills/` in your project, or into `~/.claude/skills/` for every project:

```bash
git clone https://github.com/agilisdating/agilis-ads-api.git
cp -r agilis-ads-api/skills/agilis-ads-* ~/.claude/skills/
```

Other tools that support Agent Skills read the same folders; see their documentation for where to put them.
