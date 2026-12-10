---
name: run-email-automations
description: Create, edit, publish, activate, and review Saisify email sequences, delivery settings, results, and pending approvals.
---

# Run Saisify email automations

1. Locate the owned app with `list_apps` and its workflow with `list_automations`. For a new workflow, use `list_automation_suggestions` when a suggested sequence fits. For a custom workflow, read `get_automation_catalog` and use its current authoring guide, supported triggers, and placeholders.
2. Use `create_automation` to save a new draft. Use `get_automation` to read revision tokens, current graph, and editable fields before a change. Use `update_automation_draft` with the returned revision and exact editable field keys, or the full graph when replacing it. Re-read on a revision conflict and confirm any changed scope before applying the edit.
3. Surface unresolved validation problems before publication. Review the saved draft and obtain explicit confirmation before publishing, enabling automatic delivery, or activating sends. Publishing, activation, and delivery mode are separate effects. Use the tokens and version required by the live schemas.
4. Explain the current sending mode when the user chooses or changes it. Watch reports activity, approve requires review, and handle is automatic for eligible sends. Use `set_automation_delivery` and `set_automation_state` only for the requested effects. Report pending activation separately from an active workflow. Inspect its receipt with `get_automation_activation` when the catalog offers it.
5. Use `list_approvals` for pending decisions. Describe the affected message or batch, recipient scope, and effect before obtaining approval. Use `decide_approval` for the specific authorized decision. Follow an in-Saisify review link when required. Report queued delivery as queued.
6. Use the advertised results and version tools for performance or comparisons. State the time window, current status, and counts from Saisify.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
