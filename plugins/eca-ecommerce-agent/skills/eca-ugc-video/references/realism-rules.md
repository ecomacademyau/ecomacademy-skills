# The realism standard (rendering)

How to make each scene look and sound like a real person filmed it on a phone. These rules are
about rendering only; the Creative Strategist decides what the video says and how long it runs.

## 1. Archetype first: who is this?

Decide before anything else, because the script, the camera and the room all follow from it:

- age · gender · socioeconomic vibe · cultural tone · **accent and region** · confidence level

| Archetype | How they come across |
|---|---|
| Tradie | grounded, blunt, no hype |
| Baddie | playful, confident, slightly chaotic |
| Veteran | steady, emotional restraint |
| Uni student | slightly chaotic, mid-thought |
| Hotel traveller | tired, whispering, spontaneous |
| New mum | rushed, half-whispering, multitasking |
| Night-shift nurse | wrung out, dry humour, in the car after work |

Pick the person the product's real buyer would believe. Write the accent precisely
("broad Queensland Australian", "soft Irish, Dublin", "London, Estuary"), never just "Australian".

## 2. POV lock: who owns the camera?

The single biggest realism break is a camera nobody could be holding.

- **Propped** = the default for talking and demos. The phone sits on the bench, dashboard or a shelf at chest height, framing waist up; both hands free. Real videos in most home formats are filmed this way (check the strategist's format study), and it stops the model drawing a phone or a third hand.
- **Front camera** = self-confession, for walking, the car or a quick reaction. The person speaking films herself, but the phone is never in shot: write "the viewer is her front camera", never "she holds the phone".
- **Rear camera** = an interviewer's POV. Someone off-screen holds it; the subject talks to them.
- The **person holding the phone is the person speaking** unless the setup says otherwise.
- The **person being filmed never becomes the camera** mid-clip.

State the POV in the prompt in one line, and never let a later line contradict it.

## 3. Environment

Every scene is slightly imperfect, slightly cluttered, naturally lit and human: a car with a
coffee cup in the console, a kitchen bench with the toaster still out, a hotel room with the
bag half unpacked.

Never: a styled room, perfect framing, studio lighting, clean symmetrical shots.

## 4. Camera laws (anti-polish)

Always include:

- a one-hand grip, unless the setup says otherwise
- micro-shake throughout
- slightly off-centre framing
- minor exposure flicker, only when the environment would cause it (a window, a passing car)
- **one small grip adjustment around 6 to 7 seconds**
- no smooth pans, no gimbal energy, no perfect headroom

## 5. Anti-artifact safeguards

The moves that make AI video glitch, and what to do instead:

| Avoid | Because | Instead |
|---|---|---|
| Fingers near the lens | hands melt and multiply | hand stays at the edge of frame |
| Fast gestures | limbs smear | slow, small movements |
| Aggressive hair movement | hair turns to soup | hair still, or one slow tuck |
| Close-up product shots | packaging gets redrawn | allowed when the script asks: its own short, still scene with the product photo as reference; otherwise hold the product 1 to 2 feet from camera |
| Readable tiny text | gibberish lettering | label faces camera at a distance, never read out |
| Several objects in focus | the model blends them | one object of focus per scene |
| Leaning into the lens | the face warps | the person stays at arm's length |
| Long eye contact without blinking | uncanny stare | natural blinking only |

When a generation fails, find the row that matches the failure and change exactly that.

## 6. What these rules don't decide

The script's length, structure, lines, hooks, call to action and claims all come from the
Creative Strategist. Nothing in this file shortens a script, removes a call to action, or forces
a single take. These rules only decide how each scene is rendered so it looks and sounds real.

## 7. Delivery

Unless the strategist's script says otherwise, the person sounds like someone telling a mate
something: no influencer cadence, no sales voice, no big hand movements. The strategist's tone
wins whenever it says more.

## 8. Audio realism

Clean audio reads as fake. Give every scene a sound bed that belongs there: HVAC hum, a plane
engine, traffic outside the ute, expo chatter, room echo, a mug clink, a seatbelt rustle, a
kettle clicking off. The voice sits in the room, not in a studio.

## 9. Light

It has to feel like window light plus a lamp, overhead harsh LEDs, night neon spill, or a car
dashboard glow. Never a studio key light, a ring light, even beauty lighting or a colour grade.

---

## The test

> Would someone comment **"why does this feel so real?"**

Yes: keep it. If it feels like an ad: rewrite it.

## The checklist (run on every scene prompt, one line each, in the reply)

- [ ] Does it feel accidental, not staged?
- [ ] Is the POV correct and the same as the scenes either side?
- [ ] Are the hands safe?
- [ ] Is there one small moment of imperfection?
- [ ] Does the continuity block match every other scene word for word?
- [ ] Are the lines exactly the strategist's?
- [ ] Would it survive TikTok comment scrutiny?
