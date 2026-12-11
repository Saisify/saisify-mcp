---
name: create-voice-recordings
description: Turn text into a spoken recording with Saisify by choosing a voice and a voice model, making the speech, and finding the saved file.
---

# Create Saisify voice recordings

Use the voice tools individually when the current Saisify connection advertises them. Establish the exact words to read, what the recording is for, and its language before making anything.

- **Pick a voice.** Call `list_voices` each time you choose one. Narrow the list with `search`, `language`, `gender` or `kind` (`ready_made` for voices everyone can use, `mine` for voices the user made). Pass the chosen `voice_id` exactly as listed. Never invent one or reuse one from an earlier conversation, because a voice can be withdrawn. When the user names a voice, search for that name. Otherwise pick one that fits the purpose and say which.
- **Pick a model.** Call `list_voice_models`. Each model has a `name`, the `languages` it lists, and `max_characters`, the most text it reads in one request. Pass a listed `name` as `model`. When exactly one model is listed, `model` can be left out. An empty list means voice is unavailable right now.
- **Make the speech.** Call `generate_speech` with `text`, `voice_id` and a new UUID as `request_id`. Write the text the way it should be spoken. Spell out numbers, symbols and abbreviations where the reading matters, and punctuate for pacing. `language`, `speed` and `stability` are optional, and the live schema states their ranges. Split a text longer than the model's limit at sentence ends into separate requests, each with its own `request_id`. Each request becomes its own file. For a script with several speakers, make one request per speaker.
- **Read the result.** `done` returns the saved MP3 with its `file_id`, `filename` and `seconds`. The file is in the user's Files, in the Generated audio folder. `saving` or `working` means the request already exists. Call `generate_speech` again with the same `request_id` and exactly the same inputs to read it, and do the same when an answer is lost. A new `request_id` makes and charges a second recording, so never use one to check on a request.

Tell the user which voice you used by name, the recording's length, its filename, and where it was saved. Report a recording as made only when the result says `done`. If a tool refuses a request or a speech fails, relay the field, value and fix that the message names. Start again with a new `request_id` only when the message says to. A refused or failed speech takes no credits. If the client does not offer these tools, report that limitation.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
