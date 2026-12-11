# Format study (step 3b, only when vidIQ is connected)

What real, high-performing videos of a format do, so the round's scripts look like a post someone would make and still sell. The account read says what's working in the member's ads, customer voice says what buyers say, competitors say what rivals pay for. This says how real people film this kind of video right now: where the camera sits, the first line, the cut rhythm, the sound, the small mistakes that stay in.

## 0. When to run it

- **Only with vidIQ connected** (tools named `vidiq_*`). Without it, skip this step silently: no mention, no suggestion to sign up. Step 3's Meta Ads read carries on as normal.
- **Full rounds only.** In Quick mode, skip it unless the member asks.
- **Ask once, with the cost**, in the same message as the Step 0 gaps or the strategy page: "vidIQ is connected. I can study about 20 top-performing Reels and TikToks of this kind of video before writing the scripts, about {N} vidIQ credits (you have {balance}). Run it?" Price: 5 credits per search, 10 per video watched. A quick study (3 searches, 6 watched) is about 75; a full one (4 searches, 20 watched) about 220. Check `vidiq_balance` first. No yes, no spend.
- **Reuse first.** Look for `./brand/format-studies/<format-slug>.md` (and the creative log's list of studies). If a study of this format is under 90 days old, read it and only top it up (one search for the last 30 days, a few new watches). Say so: "Using the cafe-at-home study from 11 Dec, topped up with 4 new videos."

## 1. Name the format, not the product

The format is where the product lives and the moment the problem shows, said the way people post about it: "making my morning iced latte at home", "school run car chat", "packing the kids' lunches", "get ready with me before work", "Sunday reset". Take it from customer voice (the moments buyers describe) and the angle candidates. One format per study; a round with two very different angles can run two quick studies.

## 2. Search

Use `vidiq_instagram_tiktok_outlier_search`. It returns posts that beat their own creator's median, already labelled with the hook, format, camera, pacing and audio. That's the funnel's first cut, free with the search.

Run three or four searches, one per `embeddingType`:
- `concept`: the format in plain words ("making an iced latte at home, cafe drink at home").
- `format`: the filming template, no subject ("talking to camera while making my morning coffee in the kitchen").
- `hook`: the opener people use in this space ("I stopped buying coffee out, saving money on cafe coffee, dupe of my cafe order").
- Optional: a search on the buyer's world rather than the product (the parent, the shift worker, the commuter).

Always set `audienceQuery` from the buyer (`Culture/Region: Australia; Global: true; Demographics: women 30-55, busy parents;`), `datePostedAfter` about six months back, and `resultsPerPlatform` 8. Use the member's market and spelling.

## 3. Flag and cut

From the results, keep the videos that:
- are on the format (the `format` search drifts; drop anything off topic);
- a regular person could film (no studio, no high-end gear the buyer wouldn't own);
- have real reach: an outlier score of 3x or more, or 100K+ views;
- spread across creators (two at most from one creator) and both platforms.

**Mark every sponsored post** (`#ad`, "paid partnership", a brand's own account, a creator obviously selling). Sponsored posts never supply the format, the hook shape or the camera style. They go to the competitor section instead, as "creator ads", because the Meta Ad Library often misses ads a brand runs through creators. A sponsored post for a direct competitor is a finding: say so at the top of the competitor section.

## 4. Watch the best

Watch 6 (quick) to 20 (full) with `vidiq_watch_shortform_content`, in parallel, then poll `vidiq_job_poll`. Use this prompt so every breakdown has the same parts:

> Break this video down for someone recreating its filming style (not its content). Give: 1) a second-by-second beat list with what we see, the camera (selfie / propped / someone else filming / POV), framing and any camera movement; 2) every spoken line word for word with timestamps; 3) on-screen text and when it appears; 4) number of cuts and the cut rhythm; 5) audio (voice, music, ambient, sound effects); 6) where and how the product first appears and how it is handled (which hand, how close to camera); 7) the small imperfections that make it feel real (fumbles, glances, filler words, framing slips); 8) how it ends; 9) the 3 things that most make it feel like a real person's post rather than an ad.

Pick a mix: the talking formats closest to the round's angles first, then one or two of the strongest non-talking ones for contrast, then any sponsored competitor post worth knowing.

These breakdowns are written by vidIQ's AI from the video. Treat them as notes: label findings "from vidIQ's analysis", and never pass off a detail as fact if only one breakdown says it. A video watched this way counts as watched for the "only reference ads you've actually seen" rule, and its spoken lines count as a transcript.

## 5. Write the study

Count across the videos watched (and the search labels for the rest). Every finding carries a count ("5 of 6 prop the phone on the bench") and the views of the best example. Keep it to one screen:

1. **The funnel:** searches run, posts found, kept, watched, sponsored flagged, credits used.
2. **What makes them feel real:** 6 to 10 findings, each with its count. Cover the camera (where it sits, held or propped, framing, height), the first line or first frame, on-screen text, the cut rhythm, the sound, how the product enters and is handled, the imperfections that stay in, the proof moment and the ending.
3. **The 3 to 5 best originals:** platform, views (and outlier score), what it shows in one line, and why it works. No creators' names or handles in anything the member shares; "a TikTok, 1.2M views" is enough. Links stay in the study file, never in a brief unless the member asks.
4. **What to borrow and what to avoid:** what would make the ad feel native, and what would make it feel like an ad.

Save it to `./brand/format-studies/<format-slug>.md` (create the folder) with the date, and add a line to the creative log so the next round finds it.

## 6. Where it goes in the round

- **Step 4 strategy:** the format study is the fifth pile for angle candidates. It doesn't pick the angle (evidence from the account and customers does); it shapes how each angle gets filmed and which hook shapes are already working in the space. Score *demonstrable* against what the format videos actually show.
- **Step 5 hooks:** at least one hook per angle uses a hook shape the study found working (for example a specific money-maths opener, or a mid-routine context line). Shape only; never copy a real video's words.
- **Step 6 scripts:** the camera position, framing, cut rhythm and sound from the study go into the shot list and the creator spec. Default the camera to what the study found (for example propped on the bench, waist up) unless the angle needs otherwise.
- **Step 8 hand-over:** the strategy pack gets a short "What real videos of this format do" block under section 4. The creator brief's filming notes carry the camera and sound findings in plain words. "Watch these first" may list up to three organic videos from the study, each with what it shows, if the member is happy to share them with the creator.
- **AI-generated video:** when the scripts go to eca-ugc-video (or any AI video tool), the same camera, sound and imperfection findings go with them, so the render matches the format.

## 7. Never

- Copy a real video beat for beat, or lift its lines. The study gives the pieces (camera, rhythm, hook shape, tone); the script still builds this product's value.
- Use a sponsored post as the format.
- Name or tag the creators of studied videos in the pack, the brief or the reply.
- Spend vidIQ credits without the member's yes, or run a second study in the same round without asking again.
