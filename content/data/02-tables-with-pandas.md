---
title: Tables with pandas
summary: Build a table, load one from a CSV file, and get to know it before you trust it.
quiz:
  - q: What is a DataFrame?
    options: ["A table with rows and columns", "A single number", "A chart"]
    answer: 0
    why: A DataFrame is the pandas name for a table.
  - q: What does `sales.shape` give you for a table with 300 rows and 8 columns?
    options: ["(8, 300)", "(300, 8)", "308"]
    answer: 1
    why: shape is always rows first, then columns.
  - q: Why look at `dtypes` early?
    options: ["It makes the code faster", "It sorts the table", "It shows whether numbers and dates were loaded as text"]
    answer: 2
    why: You cannot add up numbers that were loaded as text, so check before doing sums.
---

## Build a small table

A table in pandas is called a **DataFrame**. You can make one from a dictionary: each key becomes a column.

```py data
import pandas as pd

students = pd.DataFrame({
    "name": ["Ada", "Bayo", "Chika"],
    "score": [82, 47, 91],
})
print(students)
```

The numbers 0, 1 and 2 on the left are the **index**: pandas gives every row a label.

By custom, everyone writes `import pandas as pd`, so you only have to type `pd`.

## One column is a Series

```py data
import pandas as pd

students = pd.DataFrame({"name": ["Ada", "Bayo", "Chika"], "score": [82, 47, 91]})
scores = students["score"]
print(scores)
print("Highest:", scores.max())
print("Average:", round(scores.mean(), 1))
```

A single column is called a **Series**. It comes with ready-made tools such as `max()`, `min()`, `sum()` and `mean()`.

## Load a CSV file

Real data usually comes from a file. `read_csv` loads it in one line.

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print(sales.shape)
print(list(sales.columns))
```

`shape` tells you the number of rows, then the number of columns.

## Look before you calculate

These three checks take seconds and save hours:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print(sales[["date", "product", "quantity", "unit_price"]].tail(3))   # the last rows
print()
print(sales.dtypes)                                                   # the type of each column
print()
print(sales.isna().sum())                                             # empty cells in each column
```

Read the types carefully: `int64` means whole numbers and `str` means text. Here `date` was loaded as text. We will fix that in the lesson on dates.

**Note:** Older versions of pandas show text columns as `object` instead of `str`. They mean the same thing here.

## A quick summary

`describe()` gives the main facts about number columns:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print(sales[["quantity", "unit_price"]].describe().round(1))
```

`count` is how many values there are, `mean` is the average, and `min` and `max` are the smallest and largest. If you see a price of 0 or a quantity of 9,000, you have found a problem early.

## Practice

Make a DataFrame of five foods and their prices. Print its shape, then the highest price and the average price.
