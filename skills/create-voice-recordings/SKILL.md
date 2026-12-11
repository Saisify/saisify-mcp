---
name: create-voice-recordings
description: Turn text into a spoken recording with Saisify by choosing a voice and a voice model, making the speech, and finding the saved file.
---

# Create Saisify voice recordings

Use the voice tools individually when the current Saisify connection advertises them. Establish the exact words to read, what the recording is for, and its language before making anything.

- **Pick a voice.** Call `list_voices` each time you choose one. Narrow the list with `search`, `language`, `gender` or `kind` (`ready_made` for voices everyone can use, `mine` for voices the user made). Pass the chosen `voice_id` exactly as listed. Never invent one or reuse one from an earlier conversation, because a voice can be withdrawn. When the user names a voice, search for that name. Otherwise pick one that fits the purpose and say which.
- **Pick a model.** Call `list_voice_models`. Each model has a `name`, the `languages` it lists, and `max_characters`, the most text it reads in one request. Pass a listed `name` as `model`. When exactly one model is listed, `model` can be left out. An empty list means voice is unavailable right now.
- **Make the speech.** Call `generate_speech` with `text`, `voice_id` and a new UUID as `request_id`. Write the text the way it should be spoken. Spell out numbers, symbols and abbreviations where the reading matters, and punctuate for pacing. `language`, `speed` and `stability` are optional, and the live schema states their ranges. Split a text longer than the model's limit at sentence ends into separate requests, each with its own `request_id`. Each request becomes its own file. For a script with several speakers, make one request per speaker.
- **Read the result.** Each answer has `action`, the tool's name, and `result`, which holds every field named here. A `result` whose `status` is `done` has the saved MP3's `file_id`, `filename` and `seconds`. The file is in the user's Files, in the Generated audio folder. A `status` of `saving` or `working` means the request already exists. Call `generate_speech` again with the same `request_id` and exactly the same inputs to read it, and do the same when an answer is lost. A new `request_id` makes and charges a second recording, so never use one to check on a request.
- **Read a refusal or a failure.** A refused request is a `result` whose `status` is the refusal's code and whose `message` names the field, the value and the fix. A failed speech is a `result` with `status` `failed`, a `code`, a `receipt_id` and a `message`. Start again with a new `request_id` only when the message says to, and wait a few minutes first when it says the voice service was at capacity. An input that breaks a tool's schema returns `error_code` `invalid_request` with a `message` and no `result`, so check the field against the live schema. A refused or failed speech takes no credits.

Tell the user which voice you used by name, the recording's length, its filename, and where it was saved. Report a recording as made only when the result says `done`. If the client does not offer these tools, report that limitation.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
