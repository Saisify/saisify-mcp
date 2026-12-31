---
name: make-video-ads
description: Make, copy, review and edit video ads with Saisify, with an invented presenter, a script, voice and captions. Use for a new ad, an ad or hook modeled on one that works, a saved presenter, a check or a new cut of a finished video, or one loose video clip.
---

# Make video ads with Saisify

These tools make a finished ad: the script, the presenter, the filmed shots, the voice, the cuts and the captions. Place the orders yourself with them. When the connection does not list these tools, ask for the ad in a `chat`: Saisify can place the order there. When the connection offers `list_skills` and `use_skill`, read Saisify's own guide to video ads before the first ad: it is always current.

## Choose where to start

- **An ad that already works:** `clone_ad` writes scripts for the user's product that keep its subject, plan and way of filming. For only its opening, use `clone_hook`.
- **No example yet:** find one with `research_ads`, or with `search_ad_library` and `search_social_posts`.
- **No example wanted:** `write_ad_scripts`, or `produce_ad` straight from the product facts.
- **A finished video:** `review_ad` checks it, `edit_ad` keeps the parts you list or changes the shape, `repair_ad` puts the user's own clip over one part.
- **A presenter to use again:** `search_creators` lists saved ones. `create_creator` and `clone_creator` suggest new ones and save the one the user picks.
- **A still ad picture modeled on one that works:** `clone_image`.
- **One loose clip without a script, checks or captions:** see the last section.

One thing is enough for a first ad: a sentence about the product, a link or a photo. Choose the rest yourself, such as a 10-second talking ad for Instagram Reels in 9:16 at 720p, and say what you chose. An ad does not need an app or a page.

## Order it

1. Call `estimate_cost` with `action`, the name of the tool that will run the order, and its `inputs`. Nothing starts and nothing is charged. The live schema lists the inputs of every action.
2. Show the user what will be delivered, the expected credits, the maximum for the whole order and the balance it needs. Respect a lower limit the user gives with `max_credits`.
3. After a clear yes, call that tool with the `quote_id` and a new UUID as `request_id`. A `quote_id` expires, and any change needs a new estimate. An order over the automatic limit waits and charges nothing: estimate it again with a shorter video, fewer variants or a lower resolution.
4. Follow it with `get_job`. With `after_revision` and `wait_seconds` it answers as soon as something changes. After a lost reply, send the same call with the same `request_id`, or read the order with `original_request_id`. Never order again to check on an order. `list_jobs` finds earlier ones.
5. To stop, call `cancel_job` with the `job_id` and a new UUID as `request_id`. Say that a step already sent may still finish and be charged.

`rights_confirmed` is the user's statement that they may use the files, links and words. `fictional_adult_confirmed` says that a portrait shows no real person. Ask before you send either. Never assume it.

## Give it good facts

- `product`: what is sold and the facts about it. `goal`: what the ad should make clear, and any wish for the camera or the place. `cta`: what the viewer should do. Without it a spoken ad can end without a request.
- `claims`: every figure, offer, guarantee and testimonial, word for word. The ad states no other.
- For a product people can hold, send a clear photo in `reference_images` and set `cuts_allowed` to true, so the ad can show close-ups of it in use.
- Ask how a brand or a name is said when its spelling does not tell. Save it with `save_pronunciation` and `say_as` before filming. No check hears whether a name sounds right.
- Captions are on when Saisify makes the voice, and off for the user's own recording. Ask which font, colors and place the brand wants and send them in `caption_style`, or set `burn_captions` to false for a picture without text.
- Presenters are invented adults, never a copy of a real person.

## Choose the script

Spoken words Saisify writes always wait for the user's choice. The order stops with its scripts before any video is paid for. Read them with `get_job` and `include` scripts, show every script in full, and let the user pick. Then call `resume_job` with the `job_id`, a new UUID as `request_id`, `expected_revision`, `decision_id` and `choice_id`. Change one beat with `script_edit`.

A good script opens with a sentence that gives the right person a reason to stay, and makes clear what is sold and what to do next. The user's own words go in `dialogue` and are filmed exactly as they are, so they need a hook too. About 20 words in 8 seconds sound natural.

`clone_ad`, `clone_hook` and `write_ad_scripts` make no video. To film the chosen script, call `estimate_cost` for `produce_ad` with its `job_id`, `output_id` and `revision` as `script` in `inputs`, and the same `product` text. After the user's yes, order with the new `quote_id`. Say plainly that an ad modeled on another one has a new person and new words.

## Look before you deliver

Get the file with `download_files`, the `creative_job_id` and that one file ID. Watch the whole video, if you can, or ask the user to: hands and fingers, the face, the product and its label, the captions, the sound, and how names are said. Lip movement is never checked, so say that for a spoken ad. Relay what the result reports:

- `checked` false: nobody looked at that part.
- `unplanned_cuts`: the film jumps more often than the script asks for. `at_ms` lists every cut.
- `caption_position` with `because_of`: the captions were moved off a face, hands or the product.

Name every fault you see, also a small one. Cut a part out with `edit_ad`, or put a better clip over it with `repair_ad`. For other words, change the script and film it as a new order.

## One loose clip

1. Call `list_video_models` and pick a model that takes the options you need: length, shape, sound, references. Use its exact name and only the options it lists.
2. Start with `generate_video`, `edit_video`, `extend_video` or `upscale_video` and a new UUID as `request_id`. Files go in by their IDs.
3. Follow it with `wait_for_generation` and the `receipt_ids`. The finished clip is in Files.

Every clip and every new take uses credits, so make one and show it before you make the next. The clips are not joined, captioned or checked.

If a tool reports that the account cannot run an action or lacks credits, relay Saisify's message and any link it returned as given. Do not suggest plans, prices, trials or upgrades yourself.
