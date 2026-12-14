# Planner data (the JSON the builder reads)

`scripts/build_planner.py plan.json --out "<Brand> <Year> Plan"` writes `<out>.html` and
`<out>.xlsx` (or `<out>.csv` if openpyxl isn't installed). Keep strings short: the one-pager has
room for about 45 characters per campaign or project title and 90 per reason.

No revenue anywhere: the builder stops if it finds `goal`, `target`, `revenue` or `history` keys.

```json
{
  "brand": "Store name",
  "year": "2027",
  "country": "AU",
  "headline": "One line on the year: what it's built around.",
  "launches": [{"title": "Hazelnut flavour", "month": "2027-03"}],
  "projects": [
    {"title": "Wholesale to cafes", "start": "2027-08", "end": "2027-09", "kind": "New channel",
     "reason": "You named it in the planning questions"}
  ],
  "quarters": [
    {"q": "Q1", "theme": "New customers"},
    {"q": "Q2", "theme": "..."},
    {"q": "Q3", "theme": "..."},
    {"q": "Q4", "theme": "..."}
  ],
  "months": [
    {
      "month": "2027-01",
      "season": "busy",
      "campaign": {"title": "New year, new routine email series", "type": "Series",
                   "reason": "One of last year's busiest months without a sale", "past": false},
      "project": {"title": "Creative testing rhythm", "span": "Jan to Feb",
                  "reason": "Builds toward the March launch", "continues": false},
      "tags": ["Launch"],
      "dates": ["26 Jan Australia Day"],
      "from_member": true
    }
  ],
  "key_dates": [{"date": "9 May", "label": "Mother's Day"}],
  "past_campaigns": [
    {"title": "Black Friday sale", "month": "Nov", "how": "Strongest", "chosen": true}
  ],
  "answers": {
    "launches": "Hazelnut flavour in March",
    "events": "Mother's Day, Black Friday, a coffee expo in August",
    "projects": "Wholesale to cafes; New Zealand",
    "fixed": "Away in late June"
  },
  "sources": ["Shopify: sales, discounts and products, Dec 2024 to Nov 2026", "Klaviyo: campaigns, Dec 2025 to Nov 2026"],
  "next_steps": ["January's campaign: eca-email-marketing-campaign"]
}
```

Field notes:

- `months`: exactly 12, in order. `season` is `busy`, `quiet` or `steady` (from last year's
  shape; shown as a tag only for busy months).
- `campaign.type`: one of `Sale`, `Launch`, `Event`, `Seasonal`, `Series`, `Ads`, `Other` (the card
  colour). `campaign.past: true` marks a past campaign brought back.
- `project.continues: true` marks a month that carries on a project started earlier; give the same
  title and span. The card shows "continues".
- `tags`: optional extra labels, such as `Launch`, `Event`, `New market`, `Away`.
- `from_member: true` marks a month whose campaign or project came from the member's answers.
- `launches` and `projects` feed the "at a glance" strip and the Launches and projects sheet.
- `past_campaigns`: the menu offered in Q1 and whether they chose each one.
- `answers`: the member's answers in their words, for the Notes sheet.
- `quarters[].theme`, `key_dates`, `tags`, `dates`, `next_steps` are optional.
