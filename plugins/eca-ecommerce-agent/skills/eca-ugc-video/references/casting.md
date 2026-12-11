# Casting the avatar

The avatar is the person in every clip. Get it right once, with evidence, and save it in
Higgsfield as a reusable **character Element**, so every hook test and every future video uses
the same face, clothes and voice. If each clip in a hook test has a different person, you can't
tell whether the hook or the face won.

## A. Reuse before you cast

1. Check `./ugc/cast.md` in the working folder (this skill's record of the brand's avatars).
2. Check Higgsfield: `elements_search` with `category: "character"` and the brand name as
   `query`. Only `status: completed` Elements are usable.

When the strategist's script names who's on camera, cast to that. A fitting avatar already exists? Offer it first: "Use Kaz again, the night-shift nurse? She's
in your last three videos." Consistency across a brand's videos is worth more than novelty.
Cast a new one only when the angle needs a different buyer, or they ask.

## B. Research who actually buys

No new avatar without evidence. Gather what's available, and say what wasn't.

| Source | How | What it tells you |
|---|---|---|
| The brand file | its personas, ICP and "who buys" sections | the archetypes the brand already believes in |
| A Creative Strategist pack | its customer voice section | who reviewers bought it for, and the moment, with counts |
| Meta ads (connector) | `ads_get_ad_entities`, `level: "ad_account"`, `date_preset: "last_90d"`, `breakdowns: ["age", "gender"]`, purchases and spend fields (verify names with `ads_get_field_context` first) | who actually converts, and at what cost |
| Shopify | orders by shipping province or city, last 90 days | the region, and so the accent |
| Reviews | first names, who it was bought for, the setting | life stage, the gifting angle, the real moment |

Turn it into **two or three avatar candidates**, each with:

- a working name and the archetype (`realism-rules.md` §1): "Kaz, night-shift nurse"
- age band, gender, nationality and a precise accent
- their moment: where they are when the problem hits
- **the evidence, as numbers**: "women 35–44 are 41% of purchases at the lowest cost per
  purchase; 18 reviews mention night shifts; 62% of orders ship to Queensland and NSW"

Recommend one. Without data, say so plainly and label the candidates as hunches from the brand
file. Cast from the evidence, never from a stereotype: wardrobe, setting and accent describe a
real person in that moment, not a caricature of a group.

## C. Casting portraits (cheap; get a yes first)

Generate four candidate faces for the chosen avatar with **Soul 2.0** (`soul_2`), Higgsfield's
model for a new photorealistic person from text. Quote with `estimate_image_cost` (four
portraits cost about half a credit) and ask before generating.

```
model: "soul_2"
aspect_ratio: "3:4"
quality: "2k"
count: 4
prompt: "Candid smartphone photo of [age] [gender], [nationality], [archetype detail].
[Specific ordinary clothing.] [In their environment, 2-3 imperfect details.]
[Real light source.] Natural skin texture, visible pores, no retouching, no makeup glam,
relaxed expression mid-moment, slightly off-centre framing. Not a model, not a
studio portrait."
```

Four is for **choice**, not accuracy: four different people, and they pick one. Show them;
they pick, ask for changes, or ask for another round (each round asked again). Never present a
face as anyone real.

## D. The reference set (this is where accuracy comes from)

One photo of a face leaves a video model guessing at every angle it hasn't seen, and guessing
is where faces drift. So from the chosen portrait, build a set of the **same person**, each
image at full resolution, with **Seedream 5.5** (`seedream_5_5`), the model for keeping one
identity across new views. Quote the whole set first (roughly 1.5 credits an image) and ask once.

Every request uses the chosen portrait as its reference:

```
model: "seedream_5_5"
medias: [{ role: "image_references", value: "<chosen portrait job id>" }]
```

| # | Shot | Aspect | Why it's in the set |
|---|---|---|---|
| 1 | **Character sheet**: front, three-quarter, profile, neutral and mid-sentence expressions, plain light grey background | 16:9 | every angle in one place |
| 2 | **Close front, mid-sentence**, mouth slightly open, eye level, phone-camera distance | 3:4 | the talking face the video needs most |
| 3 | **Three-quarter, holding a plain unbranded bottle at arm's length**, one-hand grip | 3:4 | hands and arm distance, the commonest failure |
| 4 | **Medium shot in their environment**, in the real light of that place | 9:16 | the person in context, framed as the clip will frame them |

Prompt each as: "The same person as the reference image: same face, same hair, same skin,
same clothes. [The shot.] Candid smartphone photo, natural skin texture, no retouching." Keep
the product out of the reference set: the avatar has to work for any product.

**Check every image against the portrait before saving:** face shape, eyes, nose, hairline,
skin tone, build, clothes. Drop anything that drifts and regenerate only that one (asked
again). Save nothing that doesn't match: one off image teaches the video the wrong face.

**Write the continuity description** at the same time. If you can't view generated images in
this session (Cowork often can't), you can't describe the face from them: write what the prompts
fixed (age, hair length and style, clothes, setting, demeanour, accent) and say "face, hair colour
and build exactly as in the reference images", or ask the member for the visible details. Never
guess a hair or eye colour you haven't seen. You can't re-inspect the images later,
and the voice can't live in an image at all, so the words are the contract: age band, face
shape, eye colour, hair (colour, length, how it sits), skin, build, any distinctive detail, the
exact clothes, demeanour, and the accent and how they talk. It goes in the Element's
description and is copied into every prompt.

## E. Save it as a Higgsfield Element

```
elements_create:
  category: "character"
  display_name: "<Brand> · Kaz, night-shift nurse"
  medias: [ { id: "<portrait job id>",      type: "image_job" },
            { id: "<sheet job id>",         type: "image_job" },
            { id: "<close front job id>",   type: "image_job" },
            { id: "<three-quarter job id>", type: "image_job" },
            { id: "<environment job id>",   type: "image_job" } ]
  description: "<the continuity description from D, then her moment and the evidence
                behind casting her>"
  properties: [ { key: "brand",     type: "text", values: ["<Brand>"] },
                { key: "archetype", type: "text", values: ["night-shift nurse"] },
                { key: "accent",    type: "text", values: ["broad Queensland Australian"] },
                { key: "age_band",  type: "text", values: ["35-44"] },
                { key: "evidence",  type: "text", values: ["<one line of numbers>"] } ]
  review_status: "approved"
```

Leave `name` out unless they give you a handle; Higgsfield derives one. Read the receipt: report
partial success plainly, and never replay an `uncertain` write without reading the Element first.

Then add a row to `./ugc/cast.md`:

```
| Avatar | Element id | Images (job ids) | Cast on | Evidence | Videos | Best result |
```

The voice can't live in an image. The accent and the way they talk go in the Element's
description and in every prompt's PERSON section, word for word, every time.

## F. Using the avatar in a clip

The Element holds the images; how they reach the video depends on the model
(`models-and-credits.md`):

- **Seedance 2.5 / MAGI-2:** pass the avatar's portrait and the close-front shot as
  `image_references` (two faces are enough; more crowds out the product and the scene board),
  alongside the product photo and the scene board.
- **Seedance 2.0:** embed `<<<element_id>>>` in the prompt where the person is described, and
  pass only the product photo in `medias`. Never put the Element id in `medias`.

Same avatar, same clothes, same environment across every hook in a test.

## Rules

- **No real people.** Never a celebrity, influencer, real customer or anyone identifiable, by
  photo, name or description.
- **The founder or a staff member as the avatar** is a different path: their own photos, with
  their say-so, uploaded and saved as an Element the same way. Never generate a lookalike.
- **Every paid step is quoted and asked**, even the cheap ones.
