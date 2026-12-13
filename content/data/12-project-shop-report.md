---
title: "Project: Shop Sales Report"
summary: Put every step together and answer a shop owner's questions with numbers, a chart and a plain-English summary.
quiz:
  - q: Why check the data before starting the report?
    options: ["To make the code longer", "Because wrong data gives wrong answers that still look right", "pandas will not work without it"]
    answer: 1
    why: The checks tell you whether the rest of the report can be trusted.
  - q: What should come first in a report to a busy shop owner?
    options: ["The main answer", "All of your code", "A list of the libraries you used"]
    answer: 0
    why: Lead with the answer. Put the details after it for those who want them.
  - q: The report shows sales fell after January. What is the honest conclusion?
    options: ["The shop is failing", "February is always a bad month", "Sales fell, and we need last year's data to know if that is normal"]
    answer: 2
    why: One year cannot show whether a pattern repeats. Say what you know and what you would still need.
---

The shop owner has asked you three questions:

1. How much did we sell, and is it going up or down?
2. Which products should we make sure never run out?
3. When do we need the most staff?

Let's answer them, step by step.

## Step 1: Load and check

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
print("Rows:", len(sales))
print("Repeated orders:", sales["order_id"].duplicated().sum())
print("Empty cells:", sales.isna().sum().sum())
print("Quantities from", sales["quantity"].min(), "to", sales["quantity"].max())
print("Dates from", sales["date"].min().date(), "to", sales["date"].max().date())
```

No repeats, no gaps, and nothing strange. We can go on.

## Step 2: How much, and which way?

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]

monthly = sales.groupby(sales["date"].dt.to_period("M")).agg(
    orders=("order_id", "count"), revenue=("total", "sum"))
print(f"Total: ₦{sales['total'].sum():,}")
print(monthly)
```

## Step 3: Which products matter most?

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]

products = sales.groupby("product").agg(
    orders=("order_id", "count"), revenue=("total", "sum"))
products["share"] = (products["revenue"] / products["revenue"].sum() * 100).round(1)
print(products.sort_values("revenue", ascending=False))
```

Two different products matter for two different reasons. Backpacks bring in the most money from only a few orders. Exercise books are in the most orders, so customers would notice quickly if they ran out.

## Step 4: When is the shop busy?

```py data
import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("shop_sales.csv", parse_dates=["date"])
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
by_day = sales["date"].dt.day_name().str[:3].value_counts().reindex(days)

fig, ax = plt.subplots(figsize=(7, 4))
colours = ["#0f7f82" if day == "Sat" else "#b9c9cf" for day in days]
bars = ax.bar(days, by_day, color=colours)
ax.bar_label(bars)
ax.set_title("Saturday is the busiest day")
ax.set_ylabel("Orders, January to June 2026")
plt.show()
```

Here the colour means something: it points at the answer.

## Step 5: Write it for a person

This is the part people read. Lead with the answers:

> **Sales report, January to June 2026**
>
> - We sold **₦2.69 million** of goods in 300 orders. January was the best month (₦685,100) and June the slowest (₦233,200).
> - **Never run out of backpacks or exercise books.** Backpacks bring in the most money (23%). Exercise books are in the most orders (87 of 300).
> - **Plan the most staff for Saturdays.** They had 70 orders, against 20 on Sundays.
>
> *What we do not know yet:* whether a quiet June is normal. We need last year's sales to compare.

Notice what is in that summary: short sentences, only the numbers that matter, a clear suggestion, and an honest note about the limits.

## Make it your own

- Add profit, using `products.csv`. Remember that one product has no cost.
- Compare the cities. Does each one buy the same products?
- Use your own data: your spending for a month, your football team's results, or your class's attendance. Remove people's names before you share it.

## Where to go next

You can now load, clean, group, join and chart data, and explain what you found. Good next steps are **SQL**, for data kept in databases, and **statistics**, for knowing how sure you can be.

Well done for finishing the course!
