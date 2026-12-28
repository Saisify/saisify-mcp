---
name: create-and-manage-images
description: Generate, edit, upscale, remove backgrounds, or place images in Files or an owned Saisify project.
---

# Create and manage Saisify images

Use the image tools individually when the current Saisify connection advertises them. Establish which image or reference the user means and whether the result belongs in Files or should also be copied into an app. Locate the exact owned app before attaching anything.

- **Generate.** Call `generate_images` with one prompt per desired image in `prompts`. Include subject, composition, intended use, style, and exact text only when needed. Use `reference_document_ids` for up to three Saisify Files the user selected as references. Set `aspect_ratio` and `size` for the place the image will run. Set `transparent_background` for a logo or a cut-out: Saisify then uses a model that can make one. `list_image_models` says what else each model takes. Images come back in the order of the prompts. If `prompts_without_image` names some, tell the user which are missing.
- **An ad picture modeled on one that works.** Use `clone_image` with a permitted reference and the user's product. It is an order: get a price with `estimate_cost` first, order after the user's yes, and follow it with `get_job`. The `make-video-ads` skill explains orders.
- **Edit or upscale.** Call `edit_image` or `upscale_image` using the selected `image_id`. An owned image ID, owned file ID, or a supported public image URL can be accepted by the live schema. A public source may be copied into Saisify Files and use storage quota. The original is kept.
- **Remove a background.** Start `remove_image_background` with the selected image. If it returns an in-progress receipt, call the same tool with the receipt alone. Omit `app_id` on that continuation.
- **Place in an app.** Pass the confirmed `app_id` on the initial image call when the user wants it copied to the project. Verify `project_path` in the result. If you get a saved `file_id` and `placement_error`, share the Files result and report the placement failure. Place the saved file with `copy_files_to_project` instead of starting another paid generation.

Do not invent real staff, premises, customers or proof of work in marketing images.

Share the returned `open_link` and state where the assets were saved. If a tool refuses the operation or the client does not offer it, report the specific limitation. Share any saved result the server returned. Keep customer imagery and references within the scope the user authorized.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
