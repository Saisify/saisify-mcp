---
name: manage-project-files
description: Find or download private Saisify Files and save or attach user-selected files when supported by the connected client.
---

# Manage Saisify project files

Use `list_files` to find owned files. Use the live search and pagination fields. Disambiguate by name, type, or date before selecting a file. For downloads, send the selected file IDs to `download_files` and relay their returned authorized links. Keep temporary file and upload URLs scoped to the requested task.

For uploads, use the path advertised by the client:

- If `upload_file_to_saisify` is offered, pass the user-selected file using the client's supported file input. Let the client complete the upload handshake. This tool saves to Files. Use the supported attachment flow separately when the user asks to attach the saved file to a chat.
- If the connection offers `reserve_file_upload` and `save_private_file`, use the exact bytes selected by the user. Reserve with a request ID, filename, content type, size, and SHA-256. Send the bytes with the returned PUT method and headers. Finalize with the receipt ID and the target chat ID if requested. Resume a pending save through the same receipt. Confirm success only when the server returns a saved file and verify the linked chat in the result.

If neither path is available or the client cannot transfer the file, have the user open Saisify Files and save the file there. Never infer that a file is attached from an upload attempt alone.

For files inside an app's code project, use the app-scoped `list_project_files`, `search_project`, and `read_project_file` tools where offered. Resolve the app and paths before using an advertised edit tool for a requested change. Keep source edits and publication as separate operations.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
