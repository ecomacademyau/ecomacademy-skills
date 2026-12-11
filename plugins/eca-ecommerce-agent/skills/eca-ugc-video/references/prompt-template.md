# The job prompt

One prompt per **job** (one generation). A job is one scene, or 2 to 4 consecutive shots with the
same person, place and references joined by hard cuts (`scene-plan.md`). Plain sentences, present
tense, specific: video models follow concrete physical description far better than adjectives ("a
coffee ring on the bench" beats "a lived-in kitchen"). Read every prompt against
`shot-check.md` before quoting it.

## The continuity block (identical in every job)

Write it once per ad and paste it into every prompt word for word. Separately generated clips
only look and sound like one shoot if they're told the same things in the same words.

```
PERSON: The woman in the first two reference images. [Continuity description from the avatar's
Element: age, look, hair, clothes, demeanour.]
VOICE: [The voice sentence, pasted unchanged into every talking job: who she is, age, region,
the accent by name, pitch, pace. e.g. "A woman in her early 40s from Sydney, general Australian
accent, warm and relaxed, not broad, mid-pitch, unhurried, a little dry."]
PLACE: [The location with its 3 to 4 imperfect details, the same in every job. Name what's
behind her.]
LIGHT: [The real light source(s).] No studio light, no ring light, no colour grade.
PRODUCT: The [product] in the third reference image. [Spell the label: "its label reads {BRAND}
in red capitals, spelled {B-R-A-N-D}".] Its shape, colours and label stay exactly as in the
reference. [Scale against something visible.]
LOOK: Ordinary vertical 9:16 phone video, natural skin texture, slight sensor noise, deep focus.
```

## The camera

Take it from the format study when the strategist handed one over (`./brand/format-studies/`).
Otherwise:

- **Propped (the default for talking and demo jobs):** "The viewer is her phone's camera, propped
  on the bench at chest height, framing her from the waist up, slightly off-centre. The camera
  doesn't move. Both her hands are free; exactly two hands in shot, both hers."
- **Selfie (only when the script calls for it: walking, the car, a quick reaction):** "The viewer
  is her phone's front camera. Her left arm reaches out of frame towards the lens, so no phone,
  no screen and no hand holding a phone is ever visible. Her right hand is free. Slight constant
  handheld shake." One free hand only: anything two-handed starts with her setting the phone
  down ("0-1s she props the phone against the fruit bowl, the view tips and settles").
- **POV / hands only:** silent; her voice comes from a talking take in the edit.

## A single-scene job

```
[CONTINUITY BLOCK]

[CAMERA]
SHOT: [seconds] seconds, one continuous shot. [The product's starting state and where every prop
is at frame 0.]

ACTION AND DIALOGUE:
[0-3s] [What she does.] Talking straight to the lens, she says, exactly once, word for word: "[the
strategist's line]"
[3-6s] [The action, with the hand named.] [If it's the proof: "She stops talking and watches the
coffee swirl into the milk for two seconds."]
[6-8s] [The reaction, if scripted.] She says, exactly once, word for word: "[line]"

AUDIO: Her voice, natural and a little roomy. Background: [2 to 3 sounds that belong here: the
fridge hum, ice clinking, the pour]. No music.
Ordinary phone video. No music, no captions, no graphics, no on-screen text.
AVOID: [this product's known failures from ./ugc/products/<product>.md], a visible phone, a
second or third hand, mirrors, blank boards or posters on the wall, studio lighting, cinematic
look, smooth camera moves, influencer delivery, sales voice, extra products.
```

## A multi-shot job (2 to 4 shots, hard cuts)

Same continuity block and camera, then whole-second beats, each new shot opening with "Cut to":

```
[0-4s] Waist up. She says, exactly once, word for word: "[line 1]"
[4-8s] Cut to closer, the same camera position. Her right hand pours one dose from the bottle into
the jigger held in her left. She says, exactly once, word for word: "[line 2]"
[8-11s] Cut back to waist up. [The state the last shot left: "the iced latte is now made, on the
bench".] She says, exactly once, word for word: "[line 3]"
```

Each new shot starts with the next prop already in hand and the action underway. Keep a sentence
inside one shot; never split it across a cut. Up to 15 seconds per job until a longer one has
passed a test take for this product.

## Notes

- **The hook jobs** use the same continuity block and end on the moment the first body job
  starts from, so the cut is invisible. Each hook is its own job so a hook test re-renders only
  the hook.
- **A product close-up** is its own job: drop PERSON and VOICE if she's out of frame, keep PLACE,
  LIGHT and PRODUCT, and say "the product held still, label facing the lens, no hands near the
  label". Silent.
- **Say which reference is which** in every prompt: person (first two), then the product photo(s).
  The storyboard is never a video reference (`scene-board.md` §4).
- **Numbers as spoken:** "thirty-nine ninety-five", "four point nine stars". No quotes inside
  quotes.
