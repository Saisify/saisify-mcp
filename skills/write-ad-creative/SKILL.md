---
name: write-ad-creative
description: Write original ad hooks, copy, headlines, scripts, and visual briefs for a Saisify campaign or funnel.
---

# Write ad creative

Use the user's offer, audience, proof, and intended next step. Ask for missing facts that would materially change the copy. If the user supplied research, use it. If they requested research, use the `research-ads-and-social` skill and ground the brief in the returned examples.

Draft variations around distinct angles. For each, include the hook, primary text or script, headline, call to action, and a visual brief when relevant. Tailor the format to the requested channel.

- Open with a hook, not an announcement: a mistake the reader may be making, a claim that needs explaining, a question they want answered. It has to make sense to somebody who has seen nothing else.
- For a spoken script, plan about 20 words for every 8 seconds, in the way people talk. Name the product, how it helps, and one clear next step.
- From an ad that works, take the angle and the way it opens, never its words, names, numbers or story.
- Attribute externally sourced claims. Use only evidence the user can substantiate for testimonials, outcomes, prices, and comparisons. Avoid copy that assumes something personal about the reader.

If the destination is an existing Saisify app, locate it with `list_apps` and use its confirmed live address when available. The ad and the page should state the same offer.

This skill writes words. When the user wants the finished video, or timed scripts that Saisify can film, use the `make-video-ads` skill. For pictures, use `create-and-manage-images`. Treat publishing and sending as separate user-authorized actions.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
