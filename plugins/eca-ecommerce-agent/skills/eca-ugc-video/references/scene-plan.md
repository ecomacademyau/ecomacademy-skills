# The scene plan

The Creative Strategist writes the ad: hooks, a body, a shot list, on-screen text, captions, the
close. This file turns that into scenes a video model can render, without changing a word.

## What a scene is

One continuous camera setup: one place, one framing, one action. A new scene starts where the
strategist's shot list cuts (a new angle, a close-up, a move to another spot) or where a talking
block changes what's on screen.

## Rules

- **Within the chosen model's clip length** (Seedance 2.5 up to 30 s, Happy Wan up to 45 s; check `models_explore`). Merge a beat under 4 seconds into
  the scene next to it; split anything over 15 at a natural pause or a breath.
- **Hooks are their own scenes.** Each opening (H1, H2, H3...) is a separate first scene, followed
  by the same body scenes. A hook test then re-renders one short scene per hook, not the whole ad,
  and the only difference between versions is the opening, which is what the test measures.
- **Time from words and action**, not words alone: about 2.5 spoken words a second, plus every
  pour, reach, walk or reveal, plus half a second of air at each end so the cut lands cleanly.
- **Lines are word for word.** Split dialogue only between sentences, never mid-sentence, so each
  scene's voice starts and ends naturally.
- **Product close-ups** in the shot list get their own scene, held still, with the product photo as
  the reference: close-ups are where packaging gets redrawn, so they're short and simple.
- **Captions and on-screen text are never generated** inside a scene. They're added at the stitch,
  from the strategist's exact wording, so they're spelt right and placed clear of the face.

## Group scenes into jobs

A **job** is one generation. Fewer jobs means fewer chances for the voice, the light and the face
to drift, and fewer clips to check. Seedance invents a voice per generation, so this is the
cheapest fix for voice drift.

- **2 to 4 consecutive shots in one job** when they share the person, the place, the framing family
  and the references: talking beats with a change of angle, or a run of simple actions in one
  spot, joined by hard cuts inside the prompt (`prompt-template.md`, multi-shot job).
- **A job of its own:** each hook (so a hook test re-renders only the hook), a product close-up
  (close-ups drift inside multi-shot jobs), a hard action (a pour into a small opening, a
  two-handed move), anything that changes place or person, and silent B-roll.
- **Up to 15 seconds per job** until a longer one has passed a test take for this product and model.
  Happy Wan can make up to 45 s and Seedance 2.5 up to 30 s, and one long take keeps one voice, but a
  failed long job loses every beat in it.
- **A failed combined job:** keep the beats that pass, re-roll only the failed beat as its own job.

## The test take

The riskiest job goes first, alone: a mechanic this product hasn't passed yet (check
`./ugc/products/<product>.md`), an open failure, a two-handed action, or the first multi-shot job.
Check it (`qa-and-edit.md`) before the rest go out. A pass sends the rest; a fail is fixed (the
prompt or the reference) and retried once as the next test. The member already said yes to the
round's quote, so this needs no new stop unless the fix costs more than was quoted.

## The plan table (show it before writing any prompt)

| Job | Scenes | Seconds | Said (word for word) | Shown | Camera |
|---|---|---|---|---|---|
| H1 | H1 | 4 | "..." | ... | propped, waist up |
| H2 | H2 | 4 | "..." | ... | ... |
| B1 | 1-2 | 10 | "..." | ... | propped, two shots |
| B2 | 3 | 6 | ... | product close-up, silent | bench |
| ... | | | | | |

Below it: the length of each finished version (hook plus body), the number of jobs to generate
(hooks plus body jobs, once), which one is the test take, and the credits for the lot plus about
30% room for re-rolls.

## When a line can't be rendered

Some things video models do badly: reading small text aloud from a label, fast hand movement,
two people talking over each other, a face very close to the lens. If the script needs one, say
which line and why, and offer the closest renderable version **as a question to the member**. The
strategist's script stays as written until they choose.
