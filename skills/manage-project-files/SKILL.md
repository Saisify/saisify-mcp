---
name: manage-project-files
description: Find, download, save and sort private Saisify Files, attach them to a chat, place them in an app's project, or import a project ZIP.
---

# Manage Saisify project files

## Find and download

Use `list_files` to find owned files. It lists the most recently updated first. Follow `next_cursor` as `cursor` until `complete` is true. Disambiguate by name, type, or date before selecting a file.

For downloads, send the selected IDs to `download_files`. One file returns a link that works for 60 seconds, so use it at once. Several files start a ZIP: call again with the returned `job_id` until it has a link. For a finished file of an ad order, add its `creative_job_id`. Keep temporary file and upload links scoped to the requested task.

## Save

Use the path the client offers:

- If `upload_file_to_saisify` is offered, pass the user-selected file using the client's supported file input. Let the client complete the upload handshake. This tool saves to Files. Use the supported attachment flow separately when the user asks to attach the saved file to a chat.
- If the connection offers `reserve_file_upload` and `save_private_file`, use the exact bytes selected by the user. Reserve with a request ID, filename, content type, size, and SHA-256, for one file or for up to 10 in `files`. Send the bytes at once with the returned method and headers. Finalize with each receipt ID, and the target chat ID if requested. Read the result of every file: one can fail while the others are saved. Resume a pending save through the same receipt.

If neither path is available or the client cannot transfer the file, have the user open Saisify Files and save the file there. Confirm success only when the server returns a saved file, and verify the linked chat in the result. Never infer that a file is attached from an upload attempt alone.

## Sort

`create_folders` makes up to 10 folders and returns one that already exists instead of making it twice. `move_files` moves up to 10 files or folders, with everything in them. Say what will move where before a larger tidy-up.

## Use files in an app

- `copy_files_to_project` copies Files into a folder inside `public/`, such as `public/images/`. They become public when the app is published, so never use it for something people pay for.
- For a whole project, `reserve_project_upload` with `path` set to `project.zip` takes the ZIP and `import_project_zip` saves it as a private version. The ZIP can hold `index.html`, `pages.json`, `src/` and `public/`, and needs `saisify-manifest.json` at the top, mapping every other path to its lowercase SHA-256. Check it first with `validate_only`.
- Read and edit single source files with the tools in the `build-and-publish-apps` skill. Resolve the app and paths first. Keep source edits and publication as separate operations.

Call `get_build_status` after each of these before you call the change done.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
