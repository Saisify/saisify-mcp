# Saisify MCP

Saisify connects your account to AI clients so you can build and publish websites, manage email automations, research ads and social posts, create images and voice recordings, and work with project files.

| Client | Setup |
| --- | --- |
| ChatGPT and Codex | Build the plugin ZIP below for dashboard upload. For testing, add the hosted endpoint as a custom MCP server where your workspace permits it. |
| Other MCP clients | Add `https://app.saisify.com/mcp` as a remote Streamable HTTP MCP server and sign in to Saisify using OAuth. |
| Claude | Open Customize, then Connectors, click +, then Add custom connector. Name it Saisify, paste `https://app.saisify.com/mcp` and sign in to Saisify. In Claude Code, run `claude mcp add --transport http saisify https://app.saisify.com/mcp`, then `/mcp` to sign in. |

The [standard MCP config](clients/mcp.json) is available for clients that accept the Agent Plugins schema. The root `mcp.json` includes the OpenAI OAuth fields required for directory upload.

Tool availability depends on your client, the server's advertised catalog, and your account permissions. Some actions use Saisify credits. Manage or revoke connections in Saisify's connected-agent settings.

## Skills

- [Build and publish apps](skills/build-and-publish-apps/SKILL.md) covers builds, previews, publication, domains and results.
- [Run email automations](skills/run-email-automations/SKILL.md) covers drafts, sending modes, approvals and results.
- [Research ads and social posts](skills/research-ads-and-social/SKILL.md) covers searches, transcripts and research summaries.
- [Write ad creative](skills/write-ad-creative/SKILL.md) covers source-grounded copy, scripts and visual briefs.
- [Create and manage images](skills/create-and-manage-images/SKILL.md) covers generation, edits, upscaling, background removal and app placement.
- [Manage project files](skills/manage-project-files/SKILL.md) covers file discovery, private downloads, and supported uploads and attachments.
- [Create voice recordings](skills/create-voice-recordings/SKILL.md) covers choosing a voice and a voice model, speech and dialogues with optional captions, sound effects, cleaning, revoicing and transcribing recordings, saving how words are pronounced, and reading the saved result.

Call individually advertised tools directly. Use their live schemas for one-step actions and account-specific capabilities such as checking credits, searching a linked knowledge base, or reading platform reference material. The OpenAI package covers the seven workflows above.

## Build the plugin ZIP

Run `python3 scripts/package.py` from the repository root. The script prints the ZIP path under `dist/`. The package contains listing metadata, the public OAuth endpoints, the Saisify icon, and the seven skills.

Upload the ZIP in the [OpenAI Platform Plugins dashboard](https://platform.openai.com/plugins) using the verified SC Enterprises Group LLC publisher identity. For review, connect the MCP, complete domain verification, test the packaged review cases with a seeded reviewer account, and add an accessible walkthrough recording. Enter reviewer access in the dashboard. Verify the advertised tools and account-limit responses before submission.

[Support](https://saisify.com/support/) · [Privacy](https://saisify.com/privacy/) · [Terms](https://saisify.com/terms/)

## Reviewer fixtures

Use a synthetic account on a paid plan that stays active through review, with image generation access and enough credits for one image. Seed an app named Review Workshop with a saved build and a working preview, and an automation in it named Workshop Follow-up. Run the five positive and three negative cases in `plugin.json` against the deployed endpoint before using them in the portal.
