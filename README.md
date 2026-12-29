# Madhav Store | Power BI sales analysis

**Which state turned sales into profit more effectively?** In the 2018 sample, Maharashtra earned 15,035 more in sales than Madhya Pradesh. Yet Madhya Pradesh earned 419 more in profit. Its profit margin was 8.44%, compared with 6.79% in Maharashtra.

![Annual performance and quarterly profit for the 2018 Madhav Store sample](overview.svg)

## Explore the report

Download the repository using **Code → Download ZIP**, extract it and open [index.html](index.html) in a browser. The interactive viewer works offline. It uses the [published quarterly totals](quarters.json) and requires no sign-in.

1. Select **Maharashtra**. Annual sales change to 102,498 and profit to 6,963.
2. Select **Q4**. The 28 orders in this selection produced 31,431 in sales and 2,387 in profit.
3. Keep Q4 selected and choose **All states**. Sales rise to 117,661 and profit to 11,608.
4. Choose **Full year** to restore every quarter.

## What changed during the year?

| Period | Orders | Units | Sales | Profit | Profit margin |
| --- | ---: | ---: | ---: | ---: | ---: |
| Q1 | 173 | 2,008 | 161,288 | 25,942 | 16.08% |
| Q2 | 105 | 1,181 | 87,081 | 882 | 1.01% |
| Q3 | 92 | 1,017 | 71,741 | −1,469 | −2.05% |
| Q4 | 130 | 1,409 | 117,661 | 11,608 | 9.87% |
| **2018** | **500** | **5,615** | **437,771** | **36,963** | **8.44%** |

- **Q1 accounted for 70.2% of annual profit.** The annual margin hides a sharp decline after March.
- **Q3 was the only loss-making quarter.** Maharashtra contributed a loss of 1,389, while Madhya Pradesh remained profitable at 589.
- **Q4 recovered to a 9.87% margin.** A useful follow-up would examine product mix and costs. These aggregates alone cannot explain why margins changed.

## Power BI model

The analysis uses a one-to-many relationship from Orders to Details. A single order can include several products, so a count of product lines overstates the order count.

| Table | Grain | Fields used |
| --- | --- | --- |
| Orders | One row per order | Order ID, Order Date, State |
| Details | One row per product line | Order ID, Amount, Profit, Quantity |

In Power Query, treat the keys as text and parse dates as day-month-year. Preserve negative profit. Set the relationship to active with single-direction filtering from Orders to Details.

Create the [DAX measures and columns](measures.dax) individually. Sort Month Name by Month No. Use Region Group and Quarter as slicers and show sales, profit, units, orders, average order value and margin in cards.

**Average order value** is sales divided by distinct orders. Here, 437,771 ÷ 500 gives 875.54. Dividing a line amount by its quantity yields a unit price, which answers a different question. Monetary figures use the original sample units.

## Verification and privacy

Run `python check.py` with Python 3 from the repository root. It checks the viewer against the JSON, reconciles each region with the quarterly totals and validates the full-year figures. The [SQLite query](aggregate.sql) documents the grouping logic for someone with authorized local tables and ISO-formatted dates.

This is an anonymized coursework portfolio. The browser viewer recreates selected Power BI interactions using aggregate figures. The two largest states are shown separately and the remaining 17 are pooled. Each published quarterly group contains at least 19 orders. The underlying records, original Power BI file and personal recordings are excluded.

## Credits

This project adapts the Madhav Store exercise from [Rishabh Mishra’s Power BI tutorial](https://www.youtube.com/watch?v=6cV3OwFrOkk). The supplied materials also reference the [Madhav Store example report](https://github.com/shloktilokani/PowerBI---Project-1---Madhav-Store-Ecommerce). The public viewer, grouped comparisons and validation checks were prepared for this portfolio with AI assistance.
