# Changelog

## 1.3.0 (11 Dec 2026)
- After the strategy page, the member chooses how each angle gets made: create it with AI (hands straight to eca-ugc-video), film it yourself (a filming card with must-say lines and phone setup), or hand it to a creator (the creator brief). The choice shapes how the script is written and what's handed over, and shows on the strategy page as "Made by".

## 1.2.0 (11 Dec 2026)
- New optional Step 3b, the format study: when the member has vidIQ connected, the strategist finds top-performing Reels and TikToks of the round's format (vidIQ outlier search), watches the best 6 to 20, and writes a one-screen study of how real people film it (camera, first line, text, cuts, sound, product handling, imperfections, proof, ending). Asks first with the vidIQ credit cost; skipped silently without vidIQ or in Quick mode.
- Studies are saved to ./brand/format-studies/ and reused (topped up) on later rounds.
- Sponsored posts never supply the format; they're reported as creator ads in the competitor section, which catches ads the Meta Ad Library misses.
- The study shapes hooks (one working hook shape per angle), the shot list, the creator brief's filming notes and any hand-off to an AI video tool.
- A video watched through vidIQ in the study counts as watched for the "only reference ads you've seen" rule.
- Scripts are written conversational, not clipped: full spoken sentences joined the way people talk, contractions, the odd filler, mixed lengths, an out-loud read test (the old "short sentences, fragments" rule produced lines that sounded like copywriting, worse in an AI voice).
- Scripts for an AI avatar are marked for a person to read aloud and approve before generation; their edits win as long as no claim, number or offer changes.

## 1.1.0 (5 Nov 2026)
- Ships in the ECA Marketing Coworker, replacing eca-ugc-scripts. Every ECA skill that handed off to eca-ugc-scripts now hands off here.
- References brought into line with SKILL.md: competitor research is a message read through the Meta Ads MCP only (no browser, no TikTok Creative Center, no Ad Library links in packs, briefs or checklists), and the store is read through Shopify rather than the browser.
- The competitor list comes from the member and their files; "find them for me" goes to eca-competitor-analysis, not a keyword search.
- The ECA Ad Concept Board and Hook Bank are pointed to for the member's own browsing, never cited or linked in a brief.
- build_brief.py adds "Prepared by Ecommerce Academy" to every brief page itself, and drops "Watch the examples first" when there are no examples.
- The brief example no longer carries example links.
- Version numbers aligned (SKILL heading, metadata and changelog disagreed).

## 1.0.0 (4 Nov 2026)
- First release. Merges eca-ugc-scripts (founder story, 3 reasons why, comment reply, the hook engine, brand-data integration) with Ad Script Studio (no-guessing rule, account read, angle scoring, compliance, scorecard, creative log).
- The strategist chooses the angle, hooks and format from the evidence; the member approves a one-page strategy.
- New formats: yapper, problem-solution demo, us vs them, testimonial, unboxing.
- Scripts: creative_read.py (replaces gap.py; 4PI thresholds, recent vs earlier fatigue split, landing-page gap detection), check_copy.py, build_brief.py.
- Quick mode for "just give me something to film".
- Removed: the logged-out Ad Library scraper. Competitor research uses the Meta Ads MCP, a teardown, or ads the member describes.
