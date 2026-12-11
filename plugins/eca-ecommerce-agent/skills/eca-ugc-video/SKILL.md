---
name: eca-ugc-video
description: "Turn a script into a finished AI-generated UGC video ad in Higgsfield. Works with an ECA Creative Strategist script, the member's own script, or a quick script it writes from the store and reviews. A person reads the spoken lines aloud and approves a conversational version, then it casts or reuses a researched avatar saved in Higgsfield, groups scenes into as few generations as possible with the same person, product, place and voice, checks a storyboard first, checks every take frame by frame, and edits the clips into one tight video with levelled sound and captions. Every scene should look and sound like a real person filmed it on a phone. Quotes the credit cost against the Higgsfield balance and only generates on a yes. Use whenever someone wants an AI UGC or AI actor ad, a talking-head ad without filming, a script made into an AI video, a reusable AI avatar, or to test hooks without a creator. Needs Higgsfield."
metadata:
  version: "1.3.0"
---

# AI UGC Video v1.3.0

Turns a script into a finished AI-generated UGC video ad in Higgsfield: the script broken into
scenes, each scene generated with the same person, product, place and voice, then edited into one
video with its captions.

**The approved script decides everything creative**: the angle, the hooks, the length, the
structure, the call to action, the claims, the captions. It can come from the **Creative
Strategist** (the best start), from the member, or from a quick script written here (Step 0).
This skill's job is the rendering: making each scene look and sound like a real person filmed it
on a phone, and making the scenes join up as one video. Wherever a step below says "the
strategist's script", read "the approved script".

## Step 0: Higgsfield and the script

1. **Higgsfield.** Call `balance`: it confirms the connector works and returns the credits.
   No Higgsfield tools? Stop: this needs the Higgsfield connector and a Higgsfield account with
   credits.
2. **The script.** Look in the chat and the working folder first. Then one of three routes
   (`references/standalone-script.md`):
   - **A Creative Strategist script** (`eca-creative-strategist`: its scripts page, strategy pack
     or hand-off): use it as written. This is the recommended start.
   - **The member's own script**: use it, after a claims check (every number, price, offer and
     review count checked against the store or their files; anything unconfirmed is
     `[CONFIRM]`) and the AI-actor check.
   - **No script**: offer the two options in one line: the Creative Strategist for an
     evidence-backed angle (if it's installed), or a quick script written here from five
     questions, the Shopify product, the reviews and any brand file. Go with their choice.
   Whichever route, Step 2b (the read-aloud review) comes before anything is planned or spent.
3. **What's been learned.** Read `./ugc/products/<product>.md` (this product's failures and the
   wording that fixed them; create it from the template in `qa-and-edit.md` §5 if it's missing)
   and any format study the strategist saved in `./brand/format-studies/` (how real videos of
   this format are filmed: camera, framing, sound). Apply both without announcing them.

## Step 1: The product

The product photo is what keeps the product on screen looking like the real one. Use the
product the strategist chose. With Shopify, take its featured image (and a second angle if
the script shows the product closely) and bring them in with `media_import_url`; otherwise ask
for clear photos and upload them. If the script shows a kit or bundle, the reference has to show
everything in it: a bottle-only photo for a bottle-and-jigger pack invents the jigger.

## Step 2: The person

The strategist's script says who's on camera. Make that person a reusable Higgsfield avatar,
following `references/casting.md`:

1. **Reuse first:** `./ugc/cast.md` and the brand's character Elements. The same face across a
   brand's videos, and across every hook in a test, is the point.
2. **Otherwise cast:** research who buys (the strategist's customer evidence, Meta age and
   gender, order regions for the accent), four candidate portraits, then the accuracy set
   (character sheet plus three full-resolution shots of the same person, each checked), and
   save it as a character Element with a written continuity description. About 7 credits,
   quoted and asked first.

If the strategist named a real person to film (the founder, a staff member), a generated video
never imitates them. Use their own photos with their say-so, or swap in a cast avatar and say so.

## Step 2b: The spoken script (a person reads it aloud)

An AI actor says every word exactly as written, with none of the softening a real creator adds, so
a script that reads fine on the page comes out sharp, short and robotic. Before any planning or
spending, follow `references/spoken-script.md`:

1. Lay out every line as it will be heard (numbers and URLs as spoken), with its seconds.
2. Flag the lines that would sound written: clipped runs of short lines, no joining words, lists
   of three, no contractions, copywriter words, unsayable symbols, stacked facts.
3. Show the original next to a conversational version that only changes delivery (joins, "so" and
   "and", contractions, the odd filler where a real person would, the buyer's own words), never
   what's claimed: no new claim, number, offer, review or call to action.
4. Ask the member to **read both out loud** and choose the original, the spoken version or their
   own edits. Their edits win as long as no claim, number or offer changes.

**Nothing is planned, quoted or generated until the spoken script is approved.** The approved
version is the script from here on, and goes back into the strategist's creative log.

## Step 3: The scene plan and the jobs

Break the script into scenes, then group them into jobs, following `references/scene-plan.md`. A scene is one continuous
camera setup: one place, one framing, one action. The strategist's shot list and its 3-5
second blocks decide where the cuts go; this skill only works out how to render them.

- **Each scene fits the chosen model's clip length** (Seedance 4 to 30 s, Happy Wan 2 to 45 s; check the model). Merge beats shorter than
  4 seconds into their neighbour; split anything longer than 15 at a natural pause.
- **Each hook is its own opening scene** on the same body scenes, so a hook test re-renders only
  the first scene, not the whole ad.
- **Time every scene from the words and the action**: about 2.5 spoken words a second, plus every
  pour, reach and reveal, plus a beat of air at each end for the cut.

- **Group scenes into jobs**: 2 to 4 consecutive shots with the same person, place and references
  go in one generation, joined by hard cuts. Fewer generations means less drift in the voice,
  face and light. Hooks, product close-ups, hard actions and silent B-roll are their own jobs.
- **Pick the camera** from the format study, or propped on a surface at chest height when there
  isn't one. Propped frees both hands, which is how most real videos of this kind are filmed and
  what stops the model drawing a phone or a third hand. A selfie only when the script calls for it.
- **Name the test take**: the riskiest job, which goes first, alone.

Show the plan as a table (job, scenes, seconds, what's said, what's shown, camera) with the total
length and the total credits, before writing a prompt.

## Step 4: The scene prompts

One prompt per job, built with `references/prompt-template.md`. Every prompt carries the same
**continuity block** word for word (the person, their clothes, the voice sentence, the place, the
light, the product with its label spelled out) so separately generated clips look and sound like
one shoot. Then the job's own beats and lines, exactly as the strategist wrote them.

**Read every prompt against `references/shot-check.md`** before quoting it: the camera, the hands
and props, the product's state from beat to beat, the proof beat (the line ends on the action,
then 2 to 3 seconds of it with no words, then the reaction) and the talking rules. Most of its
lines are failures that already cost credits once.

Make each scene look real with `references/realism-rules.md`: who holds the camera, the hand
shake, the imperfect natural light, the room sound, and the safeguards that stop AI glitches.
Those rules shape how a scene is rendered, never what it says or how long the ad runs.

## Step 5: The scene board

Before any video, one storyboard image with **one frame per scene** (up to eight; two boards
beyond that), the avatar with the real product in the real place, cleaned up to look like phone
photos and checked. Follow `references/scene-board.md`. It costs a few credits; the video costs
far more. A wrong face, a redrawn product or bad hands get caught here.

If you can't view images in this session, show the board and check it with the member.

## Step 6: Model and credits, then a yes

Follow `references/models-and-credits.md`. Higgsfield's models change, so check what's on offer
**every run** (`models_explore`), keep the ones that can make a talking ad (native audio, reference
images, 9:16), and always include **Happy Wan** and **Happy Wan Prime** (one take up to 45 s, so a
whole body can be one generation and one voice, at a fraction of Seedance's price), **Seedance 2.5**
and its drafts. Quote this ad on each with `estimate_video_cost`, show one table (model, whole ad,
longest clip, notes such as "proven on this product" or "new, test clip first") against the balance,
recommend one, and **let the member choose**. A model new to the product gets a test clip first.

Show the quote as one table and **wait for a clear yes**. Credits are the member's money: one yes
covers what was quoted, and every regeneration is asked again.

## Step 7: Generate, scene by scene

1. **The test take first, alone** (the riskiest job; with nothing risky, the first talking body
   job, since it sets the voice). Check it before spending on the rest.
2. **Then the rest as one batch** (`generate_video_batch`; Higgsfield runs about six at once, so
   resubmit anything refused for the concurrency limit once a slot frees), each with the avatar
   images and the product photo(s) as references. Never the storyboard sheet: Seedance copies it
   into the room as a blank board on the wall.
3. **Check every take yourself**, following `references/qa-and-edit.md` §1: a frame sheet you
   actually look at (`sandbox_exec` with `image_paths`), the product and label first, the hands,
   no phone, nothing invented, then every word against the script from the transcript. The voice
   needs ears, so ask the member to play the talking takes back to back.
4. **Re-rolls and when to stop.** One re-roll per job, for a named fault, changing that one thing,
   and asked first. The same fault twice ends that job: change the approach (another angle, the
   action split in two, a cut-away) or cut around it. When failed jobs reach half the ad (never
   fewer than three), stop and show what passed. The credit plan (the quote plus about 30%) is
   never raised to keep retrying without the member saying so.
5. **Every failure and its fix goes into `./ugc/products/<product>.md`** as it happens, so the next
   ad's prompts start with it.

## Step 8: The edit pass

A straight join of AI clips plays slow and uneven: each clip leaves half a second to a second of
air after its lines and comes out at its own volume. Run `scripts/edit_pass.py` in Higgsfield's
sandbox, following `references/qa-and-edit.md` §2, once per hook (the hook clip, then the same
body clips). It trims every clip to its words, cuts pauses over 0.25 s down to about 0.18 s (a
scripted pause, like a sip and a reaction, is protected), gives each take one level, joins with
hard cuts, levels the ad to -16 LUFS, burns short captions placed clear of the face and product,
and re-transcribes the result. Free: no generation credits. Then check the final (§3): the
transcript, a frame sheet, the report, and a fresh-eyes agent when one is available. Match any
clip whose colour is visibly off before the pass (§4).

The strategist's on-screen text is a separate pass; the video model never draws text.

**One voice across the scenes.** Grouping scenes into jobs and pasting the same voice sentence
into every prompt prevents most drift. If the member still hears it, fix it once per avatar: cut 20 to 60 seconds of her lines from
the scenes that sound right, clone it (`create_voice_from_confirmed_audio`, about 40 credits when
this was written; accounts have a small custom-voice limit), save the voice id in `cast.md`, then
run `voice_change` (voice_type `element`) on each stitched cut. Timing is kept, so lip sync holds.
Quote and ask first; neither tool shows a price before it charges, so check the balance before and
after and report the difference.

## Step 9: Hand over

- The finished video for each hook (uploaded with `media_upload` so it has a link), the edit
  report, the scene plan, every prompt and model used.
- Save the run to `./ugc/<yyyy-mm-dd>-<product>-<angle>.md` (scenes, prompts, job ids, credits) and
  update the avatar's row in `./ugc/cast.md`. Winning scenes and prompts are the asset.
- Use the strategist's ad names and draft ad copy, and remind the member, once, of
  `references/ai-actors-and-the-law.md` and to turn on Meta's AI disclosure.
- Results go back into the strategist's creative log, so its next round starts from the winners.

## Rules

- **The approved script decides everything creative.** Never shorten, reorder or add to it on
  your own once it's approved. The one change allowed is delivery, at Step 2b: you propose a
  conversational version, a person reads it aloud and approves it, and no claim, number or offer
  changes. If a line can't be rendered, say so and ask the member.
- **Only real facts in any script, whoever wrote it.** A claim with no source in the store, the
  reviews or the member's files is `[CONFIRM]` and never generated unconfirmed.
- **Never generate without a quoted cost and a clear yes.** Every regeneration is asked again.
- **No real people.** Never a celebrity, influencer, real customer or anyone identifiable.
- **An AI person never claims an experience as fact.** If a script line does, flag it before
  generating (`references/ai-actors-and-the-law.md`).
- **No invented packaging.** Product on screen only with a real product photo as the reference.
- **One avatar per ad and per hook test.** Same face, clothes and place in every scene.

## Reference files

- `references/standalone-script.md`: working without a Creative Strategist script (the member's own, or a quick script written here)
- `references/spoken-script.md`: the read-aloud review of the spoken lines, before anything is planned
- `references/shot-check.md`: the checklist every prompt is read against before it costs anything
- `references/qa-and-edit.md`: checking every take, the edit pass, checking the final, colour
- `scripts/edit_pass.py`: the edit pass (runs in Higgsfield's sandbox)

- `references/scene-plan.md`: breaking the strategist's script into scenes
- `references/casting.md`: researching, casting and saving the reusable avatar
- `references/prompt-template.md`: the per-scene prompt and its continuity block
- `references/realism-rules.md`: how to make a scene look real (rendering only)
- `references/scene-board.md`: the storyboard before the video, its cleanup and check
- `references/models-and-credits.md`: Seedance 2.5, Seedance 2.0 and MAGI-2, per-scene pricing
- `references/ai-actors-and-the-law.md`: what an AI person can and can't say
