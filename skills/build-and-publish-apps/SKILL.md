---
name: build-and-publish-apps
description: Build, edit, preview, publish, and inspect results, access or domains for Saisify websites, funnels, courses, and apps.
---

# Build and publish Saisify apps

Find an existing app with `list_apps` and `name_query`. Resolve multiple matches before writing. Use `list_chats` to locate a related conversation. Retrieve only the context needed for the task.

## Build or change it

There are two ways. Pick one for each task and say which.

**Saisify does the work.** Use `chat` for a build or change that Saisify should design and implement.

- Include the user's goal and constraints. Use `app_id` for an existing app or `chat_id` to continue a conversation. Omit both for a new build.
- Follow the returned chat with `wait_for_chat` or `check_progress`. Show build questions word for word and send only the user's answers with `answer_questions`. Show a pending approval from `list_approvals` and send only the user's decision with `decide_approval`.
- An approval can remove data. For `collection_removal`, show the app, every collection and its number of records. For `file_deletion`, show the exact file. Send `confirm_removal` or `confirm_deletion` only after the user approved exactly that.
- If the user asks to stop, use `stop_chat`.
- A video ad is not a chat request. Use the `make-video-ads` skill.

**You write the files.** Use the project tools when the user wants you to write the site, or for a small exact change.

- For a new site, call `create_website` with a new UUID as `request_id`, a `name` and `pages`: finished text pages in the standard layout, or an empty list for a project you fill yourself.
- Read with `list_project_files`, `search_project` and `read_project_file`. Before you use a platform feature such as checkout, a contact form or member sign-in, read its topic with `read_platform_reference`.
- Save with `edit_file`, `edit_file_batch`, `write_file`, `write_project_files` or `delete_file`. Each needs a new UUID as `request_id`. Repeat a lost call with the same one. The `manage-project-files` skill covers pictures and a project ZIP.
- Call `get_build_status` after each change. Fix what it reports before you call the change done.

## Preview

Use `get_app_preview_link` for the owned app. Relay the returned status and link. Refresh an expired preview through the tool. `previous_preview` means the last change failed and the link shows the version before it. A preview or completed build does not establish that the app is public.

## Publish

1. Call `publish_app` with `action: "review"` and show the exact app, version and link. Look for `removals` in the answer first: if it is there, this version would delete live data. Show each collection and how many records it holds, and ask as `approval_prompt` says.
2. After explicit confirmation, call `action: "publish"` with the returned `version_id` and `operation_id`, `confirm_publication: true`, and `release_id` when the review gave one.
3. A publish answer can bring `removals` too. Then nothing was published: ask about the data the same way, and only after a yes publish with the `operation_id` of that answer.
4. If the version changes, review the new one and ask again. If a reply is lost, repeat the same call with the same `operation_id`.

Treat `queued` and `pending` as not finished, and read the status later with `action: "status"`. Report `unconfirmed` as unconfirmed. Share `live_url` only when it holds an address. For unpublishing, show the affected release and confirm it with the user before sending the reviewed `release_id` and `confirm_unpublication: true`.

## Access, sales and settings

- `app_get_access` shows who can open the app. Change it with `app_set_access`, its `revision` and the user's choice. For a public site with a private members' area, keep everyone as the audience and turn sign-in on. Before you turn sign-in off, tell the user that it cancels invites that are still open. Saving does not publish.
- `app_add_download` attaches one ZIP from Files to one paid plan and replaces the earlier ZIP for its buyers once the safety scan passes. While the answer says `processing`, it is not done: repeat the same call to check. `app_add_paid_video` saves a video that only buyers of the named products can watch. Confirm the file and the plan or product first.
- `check_app_settings` and `edit_app_settings` cover the words beside the marketing email box. Change them only when the user asks, in the user's words.

## Domains and results

For custom domains, read `get_app_domains`, and confirm the requested hostname. A root domain and its www address are connected together, so get an OK for both before `connect_app_domain`. Then relay the DNS records exactly. Report saved configuration and observed verification separately using `check_app_domain`. For sending domains, use `get_email_domains` and `check_email_domain`, then set the verified domain the user chose with `set_app_sending_domain`.

Use `get_app_results` for page views, lead submissions, and recorded orders. Report the date range returned by Saisify.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
