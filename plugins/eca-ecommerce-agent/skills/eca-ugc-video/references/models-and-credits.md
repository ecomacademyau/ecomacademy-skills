# Models and credits

Prices change, so always quote with `estimate_video_cost`; never from this file. Price scales
with seconds. As a guide when this was written, Seedance 2.5 at 720p was about 7 credits a second
(105 for 15 s), a Seedance 480p draft about 3 a second (45 for 15 s), and MAGI-2 about 2.5 a second
(37.5 for 15 s).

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

## Choosing, from the balance

1. `balance` → credits.
2. Quote both with `estimate_video_cost` (same prompt, duration and medias).
3. With a saved avatar, quote Seedance 2.0 as well.
4. Recommend:
   - **Seedance 2.5** if the credits cover the whole ad on Seedance with about a third to spare:
     room to regenerate a scene or two.
   - **MAGI-2** if they cover the ad on MAGI but not that: say why in one line.
   - **Neither:** show both prices against the balance and offer `show_plans_and_credits`.
5. One line to the member, then wait for a yes:
   > "Whole ad, 5 scenes, 34 s: Seedance 2.5 238 credits · drafts 102 · MAGI-2 85 · you have
   > 268. I'd draft first, then finalise the scenes you like. Generate the drafts?"

They can always choose the other one. Never switch models after the yes without asking.

## Other models, if they ask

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
