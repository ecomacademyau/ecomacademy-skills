# The shot check (read every prompt against this before it costs anything)

Each line is a failure an AI video model makes, and the prompt wording that prevents it. Most
were learned the expensive way. Fix what fails, then quote.

## The camera

1. **Default to the camera the format uses.** If the strategist handed over a format study
   (`./brand/format-studies/`), use its camera: for cafe-drink-at-home that's the phone propped
   on the bench at chest height, waist up, slightly off-centre. With no study, propped on a
   surface is the default for talking and demo scenes; an arm's-length selfie only when the
   script calls for it (walking, in the car, a quick reaction).
2. **Never write "she holds the phone".** The model draws a phone and an extra hand. Write "the
   viewer is her phone's camera, propped on the bench" or, for a selfie, "the viewer is her
   front camera; her left arm reaches out of frame towards the lens, so no phone and no hand
   holding a phone is ever visible".
3. **Describe what's behind her.** An empty wall gets filled with whatever the model invents
   (once, a blank whiteboard). Name two or three things: timber cupboards, a window, the side
   of the fridge.
4. **No storyboard sheets as video references.** Seedance copies a multi-frame board into the
   room. The board is for checking only.

5b. **Chain the scene with a frame.** When a clip must carry straight on from the one before
   (same kitchen, same drink, same state), export the last good frame of the earlier clip, upload
   it (`media_upload`) and add it as an extra reference with a SCENE MATCH line: "the fifth
   reference image is the moment just before this shot: same kitchen, same light, same glass and
   drink; do not use a different kitchen". Name the room's landmarks and describe the drink or
   product state in plain words, plus its wrong versions in the avoid line ("dark coffee, cola").
   Without it, a clip generated on its own can drift to a different room or a different drink.

## Hands and props

5. **Count the hands.** A selfie leaves one free hand. Anything needing two (pouring into a
   jigger, opening a jar, mixing) needs the camera propped, or a planned "she sets the phone
   down" beat first. Write "exactly two hands in shot, both hers".
6. **Every prop is in shot from frame 0, and things only leave the frame.** A hand that leaves
   to fetch something comes back as a jump cut or with a duplicate. Start the scene with the
   bottle already on the bench or in hand.
7. **Props the scene doesn't use stay out of it.**
8. **Name the hand and the side** for every action ("her right hand pours, her left steadies the
   jigger").
9. **Track every item:** where it starts, which hand, where it ends. A bottle set down is in one
   named place, never two.

## The product

10. **Spell the label out.** "Copy its label exactly as in the reference: the word {BRAND} in red
    capitals, spelled {B-R-A-N-D}, on a white label." Without it the model misspells it (once, an
    S became a Z). Put the likely misspelling in the avoid line.
11. **State scale against something visible** ("a 300 ml bottle, the height of her hand").
12. **Every state change gets its own beat**: the cap off, the dose poured, the drink made. Never
    let a change happen across a cut, and never repeat one in the next scene (once, S3 poured a
    second latte after S2 had already made it). The next scene's prompt states the new state
    plainly: "the iced latte is already made, on the bench".
13. **A real use that takes 2 seconds or more** (a full sip, a pour, a shake) gets enough time in
    its scene and no speech over it.

## The proof beat

14. **Talk into it, then let it play.** The line ends on the action, then 2 to 3 seconds of the
    action with no words (the pour swirling into the milk, the sip), then the short reaction.
    Write the silence in: "she stops talking and watches the coffee swirl for two seconds".

## Talking

15. **One voice sentence per person, pasted unchanged** into every scene where they talk: who
    they are, age, region, accent by name, pitch, pace. Same framing (facing the lens) in every
    talking scene.
16. **Name the eyeline**: "talking straight to the lens". A look away comes after the line.
17. **Lines word for word, once:** `She says, exactly once, word for word: "..."`. Spell numbers
    as they're said ("thirty-nine ninety-five", "shop dot com dot au"). No quotes inside quotes;
    they can turn into burned-in captions.
18. **Keep one continuous line in one generation.** Never split a sentence across scenes.
19. **Close-ups, back views and hands-only shots are silent.** Their sound comes from the talking
    take in the edit.

## Every prompt ends with

20. "Ordinary phone video. No music, no captions, no graphics, no on-screen text." Captions and
    text are added in the edit, never generated.
21. The avoid line for this product's known failures (from `./ugc/products/<product>.md`).
