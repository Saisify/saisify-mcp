---
name: build-and-publish-apps
description: Build, edit, preview, publish, and inspect results or domains for Saisify websites, funnels, courses, and apps.
---

# Build and publish Saisify apps

- Find an existing app with `list_apps` and `name_query`. Resolve multiple matches before writing. Use `list_chats` to locate a related conversation. Retrieve only the context needed for the task.
- Use `chat` for a build or change that needs Saisify to design or implement it. Include the user's goal and constraints. Use `app_id` for an existing app or `chat_id` to continue a conversation. Omit both for a new build. Use `create_website` when it is offered and the user supplied finished copy and page content.
- Follow the returned chat with `wait_for_chat` or `check_progress`. If it needs answers or an approval, show the current questions or approval to the user and send only their decision with the matching tool. If the user asks to stop, use `stop_chat`.
- Use `get_app_preview_link` for the owned app. Relay the returned status and link. Refresh an expired preview through the tool. A preview or completed build does not establish that the app is public.

For publication, use `publish_app` with `action: "review"` and show the exact app and version. After explicit confirmation, publish the reviewed version using the returned identifiers and `confirm_publication: true`. If the version changes, review the new version. Treat a queued result as pending and obtain its status using the returned publication ID. For unpublishing, show the affected release and confirm it with the user before sending the reviewed release ID and `confirm_unpublication: true`.

For custom domains, read `get_app_domains`, confirm the requested hostname, use `connect_app_domain`, then relay the DNS records exactly. Report saved configuration and observed verification separately using `check_app_domain`. For sending domains, use `get_email_domains` and `check_email_domain`, then set the verified domain the user chose with `set_app_sending_domain`.

Use `get_app_results` for page views, lead submissions, and recorded orders. Report the date range returned by Saisify.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
