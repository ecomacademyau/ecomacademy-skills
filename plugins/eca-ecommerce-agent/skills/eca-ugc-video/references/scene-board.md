# The scene board

A still of the ad before the ad: one frame per scene, the avatar with the real product in the
real location, cleaned up to look like phone photos, checked, and only then used as a reference
for every scene. It costs a few credits; a video costs about a
hundred. A wrong face or a redrawn bottle gets caught here, cheaply.

This is the same pipeline Higgsfield's own UGC workflow uses.

## 1. The raw board: GPT Image 2.6

One 21:9 sheet with **one equal 9:16 frame per body scene, in one horizontal row**, left to
right in scene order: four frames for a four-scene body, up to eight. More than eight scenes: two
boards, the second using the cleaned first as a reference too, so the person and place carry over.

Hook scenes get one extra frame each on a separate small board (or the first frames of the
main board when there are only one or two hooks), so each hook's opening framing is checked too.

```
model: "gpt_image_2_6"
aspect_ratio: "21:9"
resolution: "2k"
quality: "high"
medias: [ { role: "image_references", value: "<product media id>" },          # @Image1
          { role: "image_references", value: "<avatar portrait job id>" },    # @Image2
          { role: "image_references", value: "<avatar close-front job id>" } ] # @Image3
```

Declare every reference in the prompt, in the same order as `medias`, because the declarations
are what bind them:

```
@Image1 is the product: keep its exact shape, colours and real label. @Image2 and @Image3
are the person: keep the exact face, hair, skin, build and clothes.

A photorealistic storyboard sheet: exactly [n] equal vertical 9:16 frames in one
horizontal row, thin white gutters, no text, no numbers, no captions.
Every frame: smartphone footage of the person from @Image2, framed as the scene plan says,
[environment, 2-3 imperfect details], [real light], one-hand grip, slightly off-centre.
Frame 1: [scene 1: framing, what she's doing, expression].
Frame 2: [scene 2].
...one line per scene, in order, matching the scene plan.
Same person, same clothes, same place, same light in every frame.
```

Rules for the board are the realism rules: no studio light, no ring light, no cinematic look,
no extra products, no readable small text beyond the product's real label.

## 2. The cleanup pass: Seedream 5.5 (mandatory)

GPT Image's people come out a little waxy. Pass the raw board's job id straight in as the
reference (a completed job id works; no import needed):

```
model: "seedream_5_5"
aspect_ratio: "21:9"
resolution: "2k"
medias: [ { role: "image_references", value: "<raw board job id>" } ]
prompt: "KEEP EXACTLY the framing, composition, frame layout, camera distances, poses,
identity, body, product shape and real label. Change only the micro-realism: natural skin
and material texture, gentle daylight, fine sensor noise, an authentic phone photo, deep
focus. Preserve face proportions exactly. Avoid waxy skin, beauty filters, oversaturation,
HDR glow, oversharpening and cinematic bokeh. No added watermark or text."
```

Keep the raw and cleaned job ids separately. **Only the cleaned board goes forward.** If the
cleanup fails, stop: never fall back to the raw board.

## 3. Check it

Look at the cleaned board yourself if you can view images in this session. If you can't, show
it and ask the member to check it with you. Either way, check:

- **One frame per scene**, one row, in scene order, no text added.
- **The face** matches the avatar's portrait in every frame.
- **The product** matches the photo: shape, colours, real label; no extra bottles.
- **Hands** look like hands; the product sits at arm's length.
- It looks like **phone photos**, not a shoot.

Something wrong? Fix the prompt for that specific failure and redo the raw board and the
cleanup (asked again: about 3.5 credits a pass when this was written). Two failed passes on
the same problem: simplify the frame that keeps failing.

## 4. Into the video

Don't pass the board into the video model. Tested on Seedance 2.5: given the eight-frame sheet as
a reference, it put a blank white board on the kitchen wall. Use the board to agree framing,
person and product with the member, then write each scene's prompt from its frame: the action,
the props on the bench and what's behind her, all in words.
