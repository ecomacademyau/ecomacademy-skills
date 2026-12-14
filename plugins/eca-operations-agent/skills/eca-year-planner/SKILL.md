---
name: eca-year-planner
description: "Build a one-page yearly marketing planner for a Shopify store in Ecommerce Academy style: for every month, one marketing campaign and one project that builds the business. Reads the store's history (past sales and promos, launches, email campaigns, busy and quiet months) then asks the planning questions before anything is drafted: which past campaigns to bring back, which events to be part of (suggested from their history and their country's retail calendar), what new products are launching and what new projects are coming (new markets, brands, channels, wholesale). Drafts the twelve months, lets them change anything, and only builds once they lock it in. A planning tool, not a revenue forecast: no targets or revenue figures. Delivers an ECA-branded one-page planner to print or save as a PDF, and an editable spreadsheet. Use for a yearly or 12-month marketing plan, marketing or campaign calendar, year planner, planning next year, or what to run each month."
metadata:
  version: "1.0.0"
---

# ECA Year Planner v1.0.0

One page for the whole year. Every month gets two things:

1. **A marketing campaign**: a sale, a launch, a seasonal or gifting campaign, an event, an email
   series, a new ad angle.
2. **A project**: a bigger piece of work that builds the business, such as a new product, a new
   market, a new brand or range, a new channel, wholesale, a subscription or loyalty program, a
   site or page rebuild.

**It's a planning tool, not a forecast.** No revenue goals, targets, growth rates or sales figures
appear anywhere in the planner, the spreadsheet or the reasons. The store's numbers are read only
to work out what to suggest (which months are busy, which campaigns worked, when launches
happened); what the member sees is the plan and the reason in words ("last year's busiest month",
"your Mother's Day campaign was one of the year's best"), never the figure.

It's an outline, not a project plan. One line per campaign and project. The detail gets written
later by the skills that do that work.

The order matters: **read the history, ask the questions, draft, let them change it, lock it in,
then build.** Nothing is drafted before the questions and nothing is built before they say it's
locked.

## Step 0: Set up

1. **Which year.** Default: the next calendar year if it's October or later, otherwise the next 12
   months starting next month. Confirm in one line.
2. **Country**, for the retail calendar (`references/retail-calendar.md`): from Shopify's store
   settings. Ask only if it's unclear.
3. **What's connected.** Check quietly: Shopify, Klaviyo, Meta Ads (and EcomOS, only to find last
   year's saved plan and to save this one). None is required; with
   nothing connected the questions carry the whole plan.

## Step 1: Read the history (quietly)

Follow `references/data-pull.md`. From the last 24 months where available, build three lists to
offer in the questions (don't show raw numbers):

- **Past campaigns:** each sale, promo, launch, seasonal campaign and email series found, with the
  month it ran and one word on how it went (strong, OK, quiet) against the months around it.
- **The year's shape:** the busy months and the quiet months.
- **Past launches:** products added each month.

Name any gap once ("no Klaviyo connected, so past emails aren't in the list") and carry on.

## Step 2: Ask the planning questions

Always, before drafting anything. Use AskUserQuestion when it's available (otherwise ask in chat).
Show the lists from Step 1 first, in a short message, so the options make sense. Then ask, in
the order and with the options set out in `references/planning-rules.md` §1:

1. **Which past campaigns to bring back** (multi-select, strongest first; "Other" to name more).
2. **Which events to be part of** (multi-select, suggested from their history and the country's
   retail calendar: the dates they did well on last year first, then the big ones they missed).
3. **What new products are launching** (names and roughly when).
4. **What new projects are coming up** (a new market or country, a new brand or product range, a
   new channel such as wholesale, Amazon or retail, a site or subscription build, or other).

Then one follow-up round for what the answers need: launch names and months, which market and
when, anything fixed (a trade show, a stock arrival, time away, a month they can't run anything).
Write each answer into the working plan as it comes in.

Then one last question: **how to fill the rest** (the months the answers don't cover):
- **Suggest them** (recommended): fill from the history and the activity library.
- **Ask me quarter by quarter**: the question mode in `references/planning-rules.md` §4.

## Step 3: Draft, change, lock in

Follow `references/planning-rules.md`. What the member said comes first: their launches, events,
projects and chosen past campaigns go in their months, then the rest is filled around them.

Show the draft as one table (month, campaign, project, key dates) with a one-line reason under each
month in words, no figures. Ask what to change. Make the changes and show it again. Repeat until
they say it's right, then ask plainly: **"Lock this in and build the planner?"** Only a yes builds.

## Step 4: Build the planner

Write the plan as JSON (`references/planner-data.md`) and run:

```
python3 scripts/build_planner.py plan.json --out "<Brand> <Year> Plan"
```

It writes:
- **`<name>.html`**: the one-page planner in the ECA design system (dark header with the ECA mark,
  green accents, Nunito Sans and Montserrat): the year's theme, the launches and big projects at a
  glance, the four quarters, twelve month cards (campaign and its type, project, tags for launches,
  events and busy months), key dates and the footer
  "Prepared by Ecommerce Academy". Fits one A4 landscape page when printed or saved as a PDF.
- **`<name>.xlsx`**: the same plan as an editable spreadsheet: a Plan sheet (one row per month,
  with owner and status columns to fill), a Launches and projects sheet, a Past campaigns sheet
  (what was offered and what they chose) and a Notes sheet.

The builder refuses a plan that contains revenue targets or a goal.

Publish the HTML as an artifact when the Artifact tool is available; otherwise share the HTML file.
Share the spreadsheet as a file. Check the page once rendered: every month filled, nothing cut off,
the footer there. Where a headless browser is available, print it to an A4 landscape PDF and
confirm it is one page.

## Step 5: Hand over and keep it

- Save the plan JSON to `./brand/year-plan-<year>.json` (and the two files beside it), so next
  year's plan and other skills can read it.
- **EcomOS:** offer to save it as a context section with `put_context` (key `year-plan-<year>`), so
  the email campaign skill, the Creative Strategist and the morning brief can see what's planned
  each month. Only on a yes.
- **Next steps, one line each:** which skill writes the first campaign (eca-email-marketing-
  campaign, eca-promotional-campaign if the ECA Promotion plugin is installed, eca-creative-
  strategist) and which helps with the first project (eca-landing-pages for a page, eca-skill-builder
  for an operations project).
- Re-running it mid-year asks the questions again for the months left and keeps what's done.

## Rules

- **Questions before drafting, a yes before building.**
- **No revenue figures** in anything the member sees: no goals, targets, forecasts, sales numbers
  or percentages. Reasons are in words.
- **Only real history.** A past campaign, launch or busy month is named only if the data or the
  member shows it. Never invent one.
- **The member decides.** Their launches, events and projects come before your
  suggestions.
- **Outline, not detail.** One line per campaign and project. No budgets or task lists beyond a
  start and end month for projects.
- **Read-only.** Nothing is changed in Shopify, Klaviyo, Meta or EcomOS, except saving the plan as
  an EcomOS context section if the member says yes.
- **Every deliverable ends with "Prepared by Ecommerce Academy".**
- No em dashes in anything the member sees. Australian spelling unless the store is elsewhere.

## Reference files

- `references/data-pull.md`: what to read from Shopify, Klaviyo, Meta and EcomOS, and how
- `references/retail-calendar.md`: retail dates by month for AU, NZ, US, UK and CA
- `references/activity-library.md`: campaign and project ideas, with when each fits
- `references/planning-rules.md`: the questions, placing campaigns and projects, question mode
- `references/planner-data.md`: the JSON the builder reads
- `scripts/build_planner.py`: builds the HTML one-pager and the spreadsheet
- `assets/eca-mark.svg`: the ECA mark, inlined by the builder
