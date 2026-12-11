# Checking every take, and the edit pass

Both run in Higgsfield's cloud sandbox (`sandbox_exec`), which has ffmpeg and faster-whisper.
Download clips there with `curl` from their result URLs. `sandbox_exec` with `image_paths` returns
images you can actually look at, so you check the takes yourself instead of asking the member to
describe them. Keep each image set under 512 KB (scale frames to 240 px wide).

## 1. Check every take before anyone sees it

In this order, **the product first, then the words**: a take with perfect words and a wrong
product fails.

1. **Frame sheet** every 0.5 s (or at 0.5, 2.5 and 4.5 s for a short clip), stacked side by side:
   ```
   for t in 0.5 2 3.5 5; do ffmpeg -v error -y -ss $t -i S1.mp4 -frames:v 1 -vf scale=240:-1 f_$t.jpg; done
   ffmpeg -v error -y -i f_0.5.jpg -i f_2.jpg -i f_3.5.jpg -i f_5.jpg -filter_complex hstack=4 -q:v 5 S1_sheet.jpg
   ```
   Look at it (`image_paths`). Check: the product and its label against the real photo; the face
   against the avatar; the hands (count them); no phone in shot; nothing invented on the wall;
   the props where they should be; no burned-in text.
2. **The words**, word timings from faster-whisper (model `small`, `word_timestamps=True`),
   against the script line. Every word there, in order. A misheard brand name in the transcript
   (a made-up word for a brand name) is a transcript problem, not a take problem; say so.
3. **The voice.** Listening is the only real check. You can't hear in this session, so the member
   plays the talking takes back to back and says whether the voice matches. Don't infer an accent
   from a transcript.
4. **Judge the usable span**: from the first required action or word to the last. Problems
   outside it are trimmed in the edit, not a failed take.

Verdicts: **pass**, **weak** (fix in the edit: a trim, a crop, a cut-away) or **reject** (re-roll,
asked first). Show one table: scene, what it shows, verdict and why, with the frame sheet of any
failure.

## 2. The edit pass

AI clips leave half a second to a second of air after each line, and each clip comes out at its
own volume. Together that's what makes a stitched AI ad feel slow and fake. `scripts/edit_pass.py`
fixes it in one run:

- trims each clip to 0.10 s before its first word and 0.08 s after its last;
- cuts every pause longer than 0.25 s down to about 0.18 s (protect a clip whose pause is part of
  the script, like a sip and "Oh. Okay.", with `"protect": true`; keep the action before the
  first word with `"keep_head": true`);
- gives each take one gain so the speech sits at the same level, with short fades at each cut so
  nothing clicks;
- joins with hard cuts and levels the whole ad to -16 LUFS, peaks under -1.5 dBTP;
- burns short captions (up to five words, white with a black outline) from the final's own word
  timings, spelled the way the script spells them;
- re-transcribes the final and reports the length, loudness, peak and any pause still over 0.25 s.

Put the script in the sandbox (write the file with a heredoc, or decode it from base64), write a
`plan.json` (format at the top of the script) and run it as a background job:
```
python3 tools/edit_pass.py plan.json
```
One plan per hook: the hook clip, then the same body clips.

**Caption placement:** look at a frame of each scene and keep the words off the face, the product
and the proof. `caption_y` is the centre as a fraction of the height (0.30 sits on the upper
chest in a waist-up shot; 0.62 is the default lower-middle). Use `caption_ranges` when a scene
needs them somewhere else. Keep them between about 0.15 and 0.75 of the height; the app's own
buttons sit lower.

**On-screen text from the strategist** (a premise line, a price) is its own pass, never generated
by the video model.

**B-roll over the talk**, when the script has it: the talking take's audio runs on under a silent
B-roll clip. Start the B-roll 0.1 to 0.4 s before the word it shows, hold it at least about a
second, and never cut back to the face for two words between two B-roll shots.

**Upload the result** before you finish the command: call `media_upload` first, then append the
`curl -X PUT` to the same `sandbox_exec` command, then `media_confirm`. Links to the finished
files go in the hand-over.

## 3. Check the final

1. Read the final transcript the way a viewer hears it. Every word, in order.
2. A frame sheet of the captioned final every 0.5 s: captions readable, never over the face or
   product, the product the same on both sides of every cut.
3. The report: loudness within 1 dB of -16, peak under -1, no pause over 0.25 s outside the ones
   you protected.
4. **A fresh look.** When the Agent tool is available, give a new agent only the final's frame
   sheet, its transcript and the script (never your opinion of it). It returns findings as
   BLOCKER (wrong product, broken word, a face that changes, a caption over the product) or NOTE
   (taste), each with its second. Fix blockers; mention notes; a note never triggers a re-roll.

## 4. Colour across clips

Separately generated clips drift: blacks lift, colour drains, white balance slides. Viewers read
it as a different day at the cut. Look at the frame sheet across the joins. If a clip is visibly
off, match it to the best-looking clip of the same place with a light grade (`eq` brightness,
contrast and saturation, or `colorbalance`) before the edit pass, and keep the product's colour
true to its photo. A change the story needs (walking outside) stays.

## 5. The product file: what this product has taught us

`./ugc/products/<product-slug>.md`, one per product, read at Step 0 and written to as things
happen (never in a batch at the end). Rules beat this skill's defaults. A fix that works twice
becomes a rule.

```
# <Product> (AI video notes)

## Rules
- <a fix that has worked twice, or anything the member stated as a rule>

## What it is on camera
- Label: <exact wording and colours, spelled out letter by letter>
- Parts in the kit: <every item; the reference photo must show them all>
- Scale: <against a hand or a glass>
- How it's used, in real time: <e.g. a dose takes about 3 s to pour>

## Failures and fixes
| Date | Job | What went wrong | Wording that fixed it | Proved by |
|---|---|---|---|---|

## Passed already (no test take needed next time)
- <mechanics that have passed, e.g. "two-handed pour, propped camera">
```
