# Reading the history

All reads are read-only. Run what's connected, skip what isn't, and name each gap once.

**The numbers stay internal.** They decide what to suggest (busy and quiet months, which campaigns
worked, when launches happened). The member sees words, never figures: "your strongest month",
"one of the year's best campaigns", "a quiet month". No revenue, percentages or targets in the
questions, the draft or the planner.

## Shopify

ShopifyQL runs through the Admin GraphQL `shopifyqlQuery` field (use the Shopify connector's
analytics tool if it has one, otherwise `graphql_query`). Rates come back as decimals
(0.024 = 2.4%). Drop the current, unfinished month from every calculation.

Use explicit dates: from the first day of the month 24 months back to the last day of last month.

**1. Revenue, orders, AOV, new and returning customers by month**

```graphql
{ shopifyqlQuery(query: "FROM sales SHOW total_sales, orders, average_order_value, new_customers, returning_customers TIMESERIES month SINCE 2024-12-01 UNTIL 2026-11-30") {
    tableData { columns { name } rows } parseErrors } }
```

**2. Discounts by month** (how heavily and when they promoted)

```
FROM sales SHOW gross_sales, discounts, total_sales TIMESERIES month SINCE ... UNTIL ...
```

Discount share = -discounts / gross_sales. A month well above the store's usual share is a
promo month. To name the promo, group by code for that month only:

```
FROM sales SHOW total_sales, orders, discounts GROUP BY discount_code SINCE 2026-11-01 UNTIL 2026-11-30 ORDER BY orders DESC LIMIT 15
```

Note: `GROUP BY`, not `BY`. Automatic discounts show as a null code. Ignore one-off unique codes
(review or win-back codes used once each); only codes with several orders, or the null row in a
spike month, are promos.

**3. Sessions and conversion rate by month**

```
FROM sessions SHOW sessions, conversion_rate TIMESERIES month SINCE ... UNTIL ...
```

A month with sessions far above normal and conversion far below is usually a traffic spike from
cheap or untargeted traffic (a viral post, a broad ad test), not real demand. Say so rather than
treating it as a peak.

**4. Top products, last 12 months**

```
FROM sales SHOW total_sales, orders GROUP BY product_title SINCE ... UNTIL ... ORDER BY total_sales DESC LIMIT 8
```

Add up variants of the same product (renamed or offer copies of one product) before saying what
share the hero carries. A null product title is shipping, tips or adjustments: leave it out.

**5. Products created (past launches)**

```graphql
{ products(first: 50, sortKey: CREATED_AT, reverse: true) { nodes { title createdAt status } } }
```

Only ACTIVE products count as launches. Ignore DRAFT, ARCHIVED, UNLISTED and anything with "test",
"copy" or "gift" placeholders in the name. A product created in a month is a launch in that month.

**6. Store country and currency:** `{ shop { name currencyCode billingAddress { countryCodeV2 } } }`

## Klaviyo (past email campaigns)

`get_campaigns` with `fields_campaign: ["definition.name","created_at"]`, a `created_at` filter
for the last 12 months, `page_size: 100`, and follow `links.next`. The result can be large: count
per month and read names only (send dates are in the name or `created_at`).

**Check the account first** (`get_account_details`): the Klaviyo account must belong to this store.
A member who runs more than one business may have a different brand's Klaviyo connected. If the
account name or sender doesn't match the store, don't use it and say so in one line.

What to pull out: how many campaigns a month, which months had a themed series or promo, and
months with nothing sent.

## Meta Ads (spend by month)

With the Meta Ads connector: account-level insights, `time_increment: monthly`, last 12 to 24
months, fields spend and purchases (or purchase value). Use it only to see when they push and when
they go quiet. No account IDs in any
output.

## EcomOS

`list_context` / `search_context` for `year-plan-` finds last year's saved plan, if any. Nothing else is
read from EcomOS: the planner doesn't use the Growth Plan or a 90-day sprint.

## What to build from it

**Past campaigns list:** every promo month (discount share well above normal, named by its main
code or by the retail date it sits on), every launch month, every Klaviyo series or promo, each
with its month and a word on how it went: strong (revenue clearly above the months either side and
the same month a year earlier), OK, or quiet. Sort strongest first. This is the menu for Q1.

**Busy and quiet months:** the top three and bottom three months of the last full year by revenue.

## The history table (internal)

One row per month for the last 24 months:

| month | revenue | orders | AOV | new | returning | returning % | sessions | CR | discount % | campaigns sent | launches | promo |

Everything in the questions and the draft is read off this table. It stays in your working notes;
it doesn't go into the plan JSON or the spreadsheet.
