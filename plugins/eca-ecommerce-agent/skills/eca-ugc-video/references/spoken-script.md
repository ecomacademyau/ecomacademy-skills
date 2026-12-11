# The spoken script: a person reads it aloud before anything is generated

A real creator softens a script as they say it: they join lines, add "so" and "like", trail off,
pick their own words. An AI actor says every word exactly as written. So a script that reads fine
on a page comes out sharp, clipped and robotic, and viewers hear "AI" before they see it. This
gate fixes that before a credit is spent.

## 1. Lay it out as it will be heard

Every line the avatar says, in order, exactly as it'll be generated: one row per line, with the
scene and its seconds (about 2.5 words a second). Numbers and URLs written as spoken ("thirty-nine
ninety-five", "shop dot com dot au"). No stage directions inside the lines.

## 2. The ear check (flag, don't fix yet)

Mark every line that would sound written rather than said:

- **Clipped runs:** two or more short lines (under about 7 words) in a row, or a line that's just
  a fragment ("Hot or iced, same bottle.").
- **No joins:** sentences that sit side by side with no "so", "and", "but", "because", "which".
- **Too tidy:** lists of three, perfect parallel sentences, no contractions ("It is" for "it's"),
  grammar nobody uses out loud.
- **Copywriter words:** "game-changer", "obsessed", "must-have", "elevate", "effortless",
  "the best part?", talking to the viewer as a shopper ("if you struggle with...").
- **Unsayable bits:** symbols, prices with dollar signs, URLs, abbreviations, a mouthful of
  product name.
- **Stacked facts:** more than one claim or number in a breath.

## 3. Offer a conversational version, side by side

Show the original and a spoken version in two columns. The spoken version only changes
*delivery*:

- join short lines into the way a person would actually say them;
- add the connective words and contractions people use;
- add a filler or a small aside only where a real person in this format would ("okay so",
  "like", "I'm not gonna lie"), never more than one every few lines;
- use the buyer's own words from the strategist's customer voice where one fits;
- vary the length: a longer line that wanders a little, then a short reaction.

It never changes **what is claimed**: no new claim, number, review, offer, price, guarantee,
brand name or call to action, and nothing that makes the AI person claim an experience as fact
(`ai-actors-and-the-law.md`). If a smoother line would need a new fact, leave a gap
(`[CONFIRM: ...]`) instead.

Example (a cafe-at-home script):

| Original | Spoken version |
|---|---|
| "Eleven minutes till pickup, and I want a proper iced latte." | "Okay, so I've got about eleven minutes before school pickup, and I really want a proper iced latte." |
| "Hot or iced, same bottle." "Oh. Okay." | "And you can do it hot or iced from the same bottle, which is handy... oh. Okay. That's actually good." |

## 4. The member reads it out loud, then decides

Ask them to read both columns **out loud**, at talking speed, ideally in the voice of the person
on screen, and to answer in one go: the original, the spoken version, or their own edits. Their
edits win, line by line, as long as no claim, number or offer changes (if one does, it goes back
to the strategist's evidence check first).

**Nothing is planned, quoted or generated until the spoken script is approved.** Longer lines mean
longer scenes, so the scene plan and the quote come after this, not before.

## 5. Keep the approved version

- It's the script from here on: the scene plan, every prompt and the captions use it word for
  word.
- Save it in the run file (`./ugc/<date>-<product>-<angle>.md`) and add it to the strategist's
  creative log under the round, marked "approved spoken version", so the next round writes in
  that voice from the start.
- Note any pattern the member corrected (for example "always join the short lines", "she'd say
  'heaps', not 'really'") in `./ugc/products/<product>.md` under Rules, or in the avatar's row in
  `./ugc/cast.md` if it's about how that person talks.
