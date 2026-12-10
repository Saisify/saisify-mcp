---
name: create-and-manage-images
description: Generate, edit, upscale, remove backgrounds, or place images in Files or an owned Saisify project.
---

# Create and manage Saisify images

Use the image tools individually when the current Saisify connection advertises them. Establish which image or reference the user means and whether the result belongs in Files or should also be copied into an app. Locate the exact owned app before attaching anything.

- **Generate.** Call `generate_images` with one prompt per desired image. Include subject, composition, intended use, style, and exact text only when needed. Use `reference_document_ids` for Saisify Files the user selected as references.
- **Edit or upscale.** Call `edit_image` or `upscale_image` using the selected `image_id`. An owned image ID, owned file ID, or a supported public image URL can be accepted by the live schema. A public source may be copied into Saisify Files and use storage quota.
- **Remove a background.** Start `remove_image_background` with the selected image. If it returns an in-progress receipt, call the same tool with the receipt alone. Omit `app_id` on that continuation.
- **Place in an app.** Pass the confirmed `app_id` on the initial image call when the user wants it copied to the project. Verify `project_path` in the result. If you get a saved `file_id` and `placement_error`, share the Files result and report the placement failure. Avoid starting another paid generation just to retry placement.

Share the returned `open_link` and state where the assets were saved. If a tool refuses the operation or the client does not offer it, report the specific limitation. Share any saved result the server returned. Keep customer imagery and references within the scope the user authorized.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
