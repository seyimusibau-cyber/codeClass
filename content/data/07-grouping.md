---
title: Grouping Data
summary: Use groupby to compare cities, products and months, the heart of most data analysis.
quiz:
  - q: What does `sales.groupby("city")["total"].sum()` give you?
    options: ["One total for the whole shop", "One total for each city", "The number of cities"]
    answer: 1
    why: groupby splits the rows by city, then sum adds up each group.
  - q: A city has the highest total but the most orders too. What else should you compare?
    options: ["The average order", "The city's name", "Nothing else"]
    answer: 0
    why: A high total can come from many small orders or a few big ones. The average shows which.
  - q: When is a pivot table useful?
    options: ["When you have one number", "When you want to delete columns", "When you compare two categories at once, such as city and payment"]
    answer: 2
    why: One category becomes the rows and the other becomes the columns.
---

"Which city sells the most?" "Which product earns the most?" Questions with the word **which** or **each** usually need grouping.

## Split, add up, compare

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
by_city = sales.groupby("city")["total"].sum().sort_values(ascending=False)
print(by_city)
```

Read it from left to right: **group** the rows by city, take the `total` column, **sum** each group, then sort.

## Several answers at once

`agg` lets you name each answer and choose how to work it out:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
report = sales.groupby("city").agg(
    orders=("order_id", "count"),
    revenue=("total", "sum"),
    average=("total", "mean"),
).round(0).sort_values("revenue", ascending=False)
print(report)
```

**Revenue** means the money coming in. Now look more carefully. Lagos has the most revenue because it has the most orders. But the average order is highest in Ibadan. One number would have hidden that.

## Shares of the whole

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
by_product = sales.groupby("product")["total"].sum()
share = (by_product / by_product.sum() * 100).round(1)
print(share.sort_values(ascending=False))
```

Percentages are often easier to understand than large amounts of money.

## Counting and counting as a share

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print(sales["payment"].value_counts())
print((sales["payment"].value_counts(normalize=True) * 100).round(1))
```

## Two categories: pivot tables

If you have used pivot tables in Excel, this is the same idea:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
table = sales.pivot_table(index="city", columns="payment",
                          values="order_id", aggfunc="count", fill_value=0)
print(table)
```

Each box is the number of orders for one city and one way of paying.

**Watch out:** Small groups are easily swayed by luck. If a group has only five orders, one more order changes the picture. Always show how many rows are behind each average.

## Practice

Group by `category` and find the number of orders, the revenue and the average order. Which category earns the most in total, and which has the highest average order?
