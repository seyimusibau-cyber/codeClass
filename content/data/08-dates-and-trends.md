---
title: Dates and Trends
summary: Turn text into real dates, then see how things change by month and by day of the week.
quiz:
  - q: Why convert a date column with `parse_dates` or `to_datetime`?
    options: ["So you can pull out months and weekdays and sort correctly", "To make the file smaller", "To remove old rows"]
    answer: 0
    why: While dates are text, pandas cannot tell which month or weekday they belong to.
  - q: Sales were 50 in May and 60 in June. What is the percentage change?
    options: ["10%", "20%", "60%"]
    answer: 1
    why: The change is 10, and 10 divided by the starting value 50 is 0.2, or 20%.
  - q: Why can comparing two months be unfair?
    options: ["Months have names", "It is always fair", "Months differ, for example in length, holidays and school terms"]
    answer: 2
    why: Think about what else was different before you explain a rise or fall.
---

## Text is not a date

When you load a CSV, dates arrive as text. Ask pandas to convert them:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
print(sales["date"].dtype)
print("First order:", sales["date"].min().date())
print("Last order: ", sales["date"].max().date())
```

## Take a date apart

`.dt` gives you the parts of a date:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
sales["month"] = sales["date"].dt.month_name()
sales["weekday"] = sales["date"].dt.day_name()
print(sales[["date", "month", "weekday"]].head(3))
```

## Sales for each month

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]
monthly = sales.groupby(sales["date"].dt.to_period("M"))["total"].sum()
print(monthly)
```

`to_period("M")` keeps the year and the month together, so January 2026 never gets mixed up with January 2027.

## Change from one month to the next

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]
monthly = sales.groupby(sales["date"].dt.to_period("M"))["total"].sum()
print((monthly.pct_change() * 100).round(1))
```

The first month is `NaN` because there is nothing before it to compare with. `pct_change` means percentage change: **(new − old) ÷ old × 100**.

Sales dropped by almost half after January. Is the shop in trouble? Maybe not. January is when the school term starts, so families buy supplies. To be sure, you would compare this January with **last** January.

## The busiest day

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
by_day = sales["date"].dt.day_name().value_counts().reindex(days)
print(by_day)
```

`reindex(days)` puts the days in the normal order. Without it, they would be sorted by size.

## Filter by date

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
april = sales[(sales["date"] >= "2026-04-01") & (sales["date"] < "2026-05-01")]
print("Orders in April:", len(april))
```

**Tip:** Use "before 1 May" rather than "up to 30 April". It still works when your dates include a time, such as 30 April at 4 pm.

## Practice

Which weekday brings in the most **money**? Is it the same as the day with the most **orders**?
