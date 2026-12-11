# Working without a Creative Strategist script

The skill works on its own. A Creative Strategist script is still the best start (its angle comes
from the account data, the reviews and competitors, and it's been through a critique loop), so
offer it once, in one line, then go with whatever the member chooses. Never block on it.

## Route A: the member brings a script

They paste it, attach it, or point to a file. It may be rough: a voice note transcript, a few
bullet points, a script from a creator brief.

1. **Read it back as spoken lines and a rough shot list**: what's said, what's shown, in order.
   Ask only what you can't render without: the product (Step 1), who's on camera if it's not
   obvious, and the length if it's way off (more than about 60 s for a feed ad).
2. **Claims check.** Every number, price, offer, review count, guarantee and health or results
   claim gets checked against the store (Shopify product page, live price, the offer on the
   landing page) or the member's files. Anything you can't find is marked `[CONFIRM: ...]` and the
   member confirms or cuts it. An unconfirmed claim never gets generated.
3. **The AI-actor check** (`ai-actors-and-the-law.md`): lines where the avatar claims a personal
   history or result as fact ("I've used this for two years", "it cleared my skin") are flagged
   with a rewrite that keeps the point without the false claim.
4. Then the read-aloud review (Step 2b): the conversational version only changes delivery.

Their script is theirs: don't restructure it or swap its angle. If something would clearly hurt
the ad (the brand name in the first three seconds, two offers in one breath, a 90-second
monologue), say so in one line as a suggestion they can take or leave.

## Route B: write a quick script here

When there's no script and the member doesn't want the full strategist round.

### 1. Five questions, one message

Ask in one go (AskUserQuestion when available), skipping anything already known:
1. **The product** (or let you pull it from Shopify).
2. **Who it's for**, in a line: the person and the moment they need it ("mums doing the school
   run who still want a proper coffee").
3. **The angle**: the one reason to buy this ad leads with. Offer two or three from what you find
   in step 2 if they're unsure.
4. **The offer and link** to close on (or none).
5. **Length**: 15, 30 or 45 seconds (30 is the default for a first test).

### 2. Pull the facts before writing

- **Shopify** (if connected): title, price and compare-at price, the product description, live
  discounts, what's in a kit or bundle. Only claims the store itself makes.
- **Reviews** (an export, a review app, or the product page): the top reasons people buy and the
  exact words they use. Two or three short phrases are enough to make the lines sound real.
- **A brand file** (`brand-data.md` from eca-brand-intelligence, if it exists): voice, words to
  avoid, claims that are off limits.
- **A format study** (`./brand/format-studies/`, if one exists): how real videos of this kind are
  filmed and which hook shapes work.

### 3. Write it

Structure (adapt to the length):

| Beat | Job | Seconds (30 s ad) |
|---|---|---|
| Hook | Stops one specific person, mid-thought. No brand name, price or "you need" | 3 to 5 |
| Problem | The moment it bites, in the buyer's words | 4 to 6 |
| Product in | Shown, not named; it's the turn in the story | 2 to 3 |
| How it works | One plain sentence with its "so" ("it's a concentrate, so one dose makes a latte") | 4 to 6 |
| Proof | Shown on camera (the action, then 2 to 3 s with no words), or a real review count | 5 to 7 |
| Close | Brand, offer and link once, in the speaker's own words; a last line that closes the story | 4 to 6 |

Rules:
- **Conversational, not clipped**: full spoken sentences joined with "so", "and", "because",
  contractions, the odd filler, mixed lengths. Numbers and links as spoken.
- **Three hooks**, each a different shape (a situation, a problem, a question or a reaction), on the
  same body, so the first render can test them.
- **Only real facts.** Every claim from step 2 or the member; anything else is `[CONFIRM]`.
- **The avatar never claims an experience as fact.** Reactions on camera ("oh, okay") are fine;
  "I've been drinking this for a year" is not.
- About 2.5 spoken words a second, plus the action time.

### 4. Show it, then the read-aloud review

Show the hooks and the script as a table (beat, line, what's shown, seconds), with the facts it
rests on and their source in one short list. Then go straight into Step 2b: the member reads it
out loud and approves or edits. From there the skill runs as normal.

## Either route: keep it

Save the approved script to `./ugc/scripts/<yyyy-mm-dd>-<product>-<angle>.md` with its sources,
and note the round in `./brand/creative-log.md` if one exists (or start one), so a later Creative
Strategist round can see what was tested and how it did.
