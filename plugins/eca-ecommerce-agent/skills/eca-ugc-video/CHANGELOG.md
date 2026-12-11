# Changelog

## 1.3.0 (11 Dec 2026)
- Model choice: every run reads Higgsfield's current video models, keeps the ones that can make a talking ad, always includes Happy Wan and Happy Wan Prime (one take up to 45 s, about a third of Seedance's price) and Seedance 2.5, quotes the ad on each, and lets the member choose. A model new to the product gets a test clip first.
- Clip lengths follow the chosen model (Happy Wan up to 45 s, Seedance 2.5 up to 30 s) instead of a fixed 4 to 15 s.

## 1.2.0 (11 Dec 2026)
- Works on its own. Three ways in: a Creative Strategist script (recommended), the member's own script (with a claims check and the AI-actor check), or a quick script written here from five questions, the Shopify product, the reviews and any brand file (references/standalone-script.md). Every route goes through the read-aloud review first.
- Only real facts in any script: anything unsourced is [CONFIRM] and never generated unconfirmed.

## 1.1.0 (11 Dec 2026)
Learned from the first full test run and from studying another realistic-UGC skill.
- Scenes are grouped into jobs: 2 to 4 consecutive shots with the same person, place and references in one generation, joined by hard cuts. Fewer generations, less drift in voice, face and light.
- One voice sentence pasted unchanged into every talking job.
- Camera defaults to propped on a surface (or what the strategist's format study found), not an arm's-length selfie.
- New shot check (references/shot-check.md): 21 failure-and-fix rules read against every prompt, including the four that cost credits on the test run (a drawn phone, a copied storyboard board, a third hand, a misspelled label) and the state repeated across scenes.
- The proof beat: the line ends on the action, then 2 to 3 s of it with no words, then the reaction.
- A test take first (the riskiest job), then one batch; one re-roll per job, the same fault twice ends that job, stop at half the ad failed, the credit plan never raised to keep retrying.
- Every take is checked frame by frame in Higgsfield's sandbox (frame sheets actually viewed), product first, then words.
- New edit pass (scripts/edit_pass.py): trims to the words, cuts pauses over 0.25 s to about 0.18 s, one level per take, -16 LUFS, captions spelled as the script, a checked report. Replaces the plain montage join.
- A product file (./ugc/products/<product>.md) of failures and the wording that fixed them, read at the start and written as things happen.
- Voice clone plus voice change kept as the fallback when drift is still heard.
- New Step 2b, the spoken script: every line laid out as it will be heard, an ear check for clipped, written-sounding lines, a conversational version side by side (delivery only, never claims), and a person reads both aloud and approves before anything is planned or generated.

## 1.0.0 (10 Dec 2026)
- First version: strategist script in, scenes generated in Higgsfield and stitched.
