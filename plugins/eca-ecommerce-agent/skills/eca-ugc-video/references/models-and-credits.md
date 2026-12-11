# Models and credits

Higgsfield adds and reprices video models often, so this skill doesn't hard-code one. Every run
starts by looking at what Higgsfield offers today and letting the member choose. Always quote with
`estimate_video_cost`; never from this file.

## 1. Build the menu from Higgsfield, every run

1. `models_explore` with `{"action": "list", "type": "video", "input": "image"}` (page through
   `next_page_token`), plus `{"action": "search", "query": "happy wan"}` so Happy Wan is never missed.
2. **Keep the models that can make this ad**: they generate native audio (a talking person needs a
   voice; a model with no audio parameter can only make silent B-roll), take `image_references` (the
   avatar and the product photo) or at least a `start_image`, and do 9:16. Note each one's longest
   clip and how many reference images it takes.
3. **Always include, when listed:** **Happy Wan** (`happy_wan`) and **Happy Wan Prime**
   (`happy_wan_prime`), **Seedance 2.5** (`seedance_2_5`) and its 480p draft, **Seedance 2.5 Flash**,
   and the cheapest talking model on the list. Add any model the member names.
4. **Quote this ad on each** with `estimate_video_cost`: the real job plan at each model's lengths
   (a model that takes longer clips may need fewer jobs).
5. **Show one table and recommend**, then the member chooses:

   | Model | Whole ad | Longest clip | Refs | Notes |
   |---|---|---|---|---|

   Notes in plain words: "proven on this product" (from `./ugc/products/<product>.md`), "new for this
   product, test clip first", "one take up to 45 s, so the body can be one generation and one voice",
   "no voice, B-roll only".

Guide prices when this was written (10 s, 720p, 9:16, with references): Seedance 2.5 70, Seedance
2.5 Flash 50, Happy Wan Prime 30, MAGI-2 25, Happy Wan 20, Wan 3.0 15 (Kling 4.0 25, but no voice).

**A model new to the product always gets a test clip first**: the riskiest job, alone, checked
frame by frame, before the rest go out. Record what it did well and badly in the product file, so
next time the menu can say "proven".

## Happy Wan and Happy Wan Prime: `happy_wan`, `happy_wan_prime`

Generation, video edit and extension with native audio. 2 to 45 seconds in one take, 480p to
1080p, up to 50 reference images, and audio references (a voice sample can steer the voice).

```
model: "happy_wan"               # or "happy_wan_prime" for higher quality
mode: "generate"
duration: 30                     # up to 45 s in one take
aspect_ratio: "9:16"
resolution: "720p"
generate_audio: true
medias: [{ role: "image_references", value: "<avatar portrait>" },
         { role: "image_references", value: "<avatar close-front>" },
         { role: "image_references", value: "<product photo>" }]
prompt: "<the prompt>"
```

Why it matters for UGC: a whole talking body can be one generation, so one voice, one light, one
room, with hard cuts written into the prompt. A `start_image` can't be combined with reference
images; to carry a scene on from the last one, pass that frame as another `image_references`
entry (`shot-check.md` 5b). `video_extend` continues a finished clip.

## Quote the whole ad, scene by scene

Quote each scene at its own duration and add them up: every hook scene plus every body scene,
once. Show one table: scene, seconds, Seedance 2.5, draft, MAGI-2, then the totals against the
balance. A three-hook test is three short hook scenes on top of one body, not three full ads.

## Seedance 2.5 (the default): `seedance_2_5`

The best product fidelity: it takes the real product photo as a reference and keeps the
packaging close to it. Native voice, 4 to 30 seconds, vertical.

```
model: "seedance_2_5"
mode: "omni_reference"           # needed for the product reference
duration: 8                      # this scene's planned length, 4 to 15 s
aspect_ratio: "9:16"
resolution: "720p"               # 1080p costs more; 720p is plenty for a feed ad
generate_audio: true
medias: [{ role: "image_references", value: "<avatar portrait job id>" },
         { role: "image_references", value: "<avatar close-front job id>" },
         { role: "image_references", value: "<product media id>" }]
prompt: "<the prompt>"
```

Say in the prompt which reference is which: "the person is the woman in the first two
reference images; the bottle is the product in the third". No storyboard image in the video
references (see `scene-board.md` §4). Without a product photo, keep the
product out of frame.

Seedance 2.5 doesn't read Higgsfield Element placeholders, so the avatar's images go in as
references directly. The Element is where they live and get their name; `elements_get` returns
its image ids.

`draft: true` renders a cheaper 480p draft that can be finalised at full resolution within
seven days. Offer it when they want to check the performance and the voice before paying for
the full render.

## MAGI-2 (when credits are tight): `magi_2`

About a third of the price, 1080p only, slower renders. Takes the product photo as a
reference too. Leave `enhance_prompt` off: it rewrites the prompt, and the realism rules are
the prompt.

```
model: "magi_2"
duration: 8
aspect_ratio: "9:16"
generate_audio: true
medias: [{ role: "image_references", value: "<avatar portrait job id>" },
         { role: "image_references", value: "<avatar close-front job id>" },
         { role: "image_references", value: "<product media id>" }]
prompt: "<the prompt>"
```

## Seedance 2.0 (reads the avatar Element natively): `seedance_2_0`

The one Seedance that takes a Higgsfield Element by placeholder, and cheaper than 2.5 (about
68 credits for 15 seconds when this was written). Offer it when Seedance 2.5's face drifts from
the avatar, or to save credits while keeping the avatar exact.

```
model: "seedance_2_0"
duration: 15
aspect_ratio: "9:16"
resolution: "720p"
generate_audio: true
medias: [{ role: "image_references", value: "<product media id>" }]
prompt: "... <<<avatar element id>>> sits in her car ..."     # the person, by placeholder
```

Never put the Element id in `medias`; the placeholder in the prompt does the injecting.

## Recommending, from the balance and the job

1. `balance` → credits.
2. From the menu (§1), recommend:
   - **The model already proven on this product** (the product file says so), if the credits cover
     the ad with about a third to spare for re-rolls.
   - **Happy Wan or Happy Wan Prime** when the body is long or the voice has drifted before: one
     take, one voice, and much cheaper. New for the product? Test clip first.
   - **Seedance 2.5** for the best product and label fidelity seen so far on this skill's runs.
   - **Drafts** (Seedance 480p, or the cheapest talking model) for a first look at a new idea.
   - **Not enough credits for any:** show the prices against the balance and offer
     `show_plans_and_credits`.
3. One table, one recommendation, then wait for a yes:
   > "Whole ad, 3 hooks plus a 40 s body: Happy Wan 120 credits (body as one take) · Seedance 2.5 546 ·
   > drafts 234 · you have 2,412. I'd try Happy Wan: a test clip first (20 credits), then the rest."

They can always choose another. Never switch models after the yes without asking. One model per ad,
so every clip looks and sounds like the same camera.

## Other models

- **Google Veo 3.1** (`veo3_1`): the most realistic people and voices, but 8 seconds maximum
  and no product reference, only a first frame. Scenes longer than 8 seconds have to be split. Good
  when the product barely appears.
- **Marketing Studio** (`marketing_studio_video`): Higgsfield's preset UGC ads with stock
  avatars. Fast, but it follows its own template rather than these rules.

## After the yes

- `generate_video` with the confirmed params (or the `quote_ref` from the estimate, so what's
  generated is exactly what was priced).
- A billing rejection ends with a `Recovery:` line naming `show_plans_and_credits`: call it
  next, so they can top up in the widget.
- On a transport timeout the job may still be running: don't resubmit. Check the returned
  job id before trying again.
