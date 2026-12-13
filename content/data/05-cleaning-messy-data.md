---
title: Cleaning Messy Data
summary: Find and fix duplicates, gaps, untidy text and numbers that are really text.
quiz:
  - q: Why do "Lagos" and "lagos " count as two different cities?
    options: ["pandas has a bug", "The small letter and the extra space make them different text", "One of them is a number"]
    answer: 1
    why: Computers compare text exactly, so spaces and capital letters matter.
  - q: What does `errors="coerce"` do in `pd.to_datetime`?
    options: ["Turns values it cannot read into empty ones", "Stops the program", "Guesses the date"]
    answer: 0
    why: The bad values become NaT (an empty date), so you can find them and decide what to do.
  - q: A quantity is missing. What should you do first?
    options: ["Always put 0", "Always delete the row", "Find out why it is missing, then choose and write down what you did"]
    answer: 2
    why: There is no single right answer. Filling with 0 can be wrong, and so can deleting.
---

Real data is untidy. People make typing mistakes, forget boxes and press the button twice. If you skip cleaning, your answers will be wrong, and they will still *look* right.

## Find the problems

`messy_orders.csv` has only ten rows, so we can see everything that is wrong:

```py data
import pandas as pd

orders = pd.read_csv("messy_orders.csv")
print(orders)
```

Take a minute to look before you read on. There are at least six problems:

- order 4 appears twice
- the cities are written in different ways (`Lagos`, `lagos `, `ABUJA`)
- one quantity and one city are missing (`NaN` means "empty")
- one date says "not known"
- one price has a comma, `4,200`, so pandas treats the whole column as text
- one order is for 200 exercise books, which may be a mistake

## Remove duplicates

```py data
import pandas as pd

orders = pd.read_csv("messy_orders.csv")
print("Before:", len(orders))
orders = orders.drop_duplicates()
print("After:", len(orders))
```

## Tidy the text

`.str` lets you use text tools on a whole column. `strip` removes spaces at the ends, and `title` makes the first letter a capital.

```py data
import pandas as pd

orders = pd.read_csv("messy_orders.csv").drop_duplicates()
print(list(orders["city"].unique()))
orders["city"] = orders["city"].str.strip().str.title()
print(list(orders["city"].unique()))
```

## Fix numbers and dates

```py data
import pandas as pd

orders = pd.read_csv("messy_orders.csv").drop_duplicates()
orders["unit_price"] = pd.to_numeric(orders["unit_price"].str.replace(",", ""))
orders["date"] = pd.to_datetime(orders["date"], errors="coerce")
print(orders[["order_id", "date", "unit_price"]])
```

The unreadable date became `NaT`, which means "not a time". It is still missing, but now pandas knows it is missing.

## Decide what to do about gaps

```py data
import pandas as pd

orders = pd.read_csv("messy_orders.csv").drop_duplicates()
print(orders.isna().sum())

orders["city"] = orders["city"].fillna("Unknown")     # keep the row, label the gap
orders = orders.dropna(subset=["quantity"])           # no quantity, so no total: leave it out
print("Rows left:", len(orders))
```

| Choice | Good when |
|---|---|
| Ask the person who made the data | You can. This is the best choice |
| Leave the row out | The missing value is essential and only a few rows have the gap |
| Label it "Unknown" | The rest of the row is still useful |
| Fill it with a typical value | You have a good reason, and you tell people you did it |

**Watch out:** Never fill a gap with `0` just to make the error go away. Zero means "none". Empty means "we do not know".

## Check strange values

An order of 200 exercise books might be a typing mistake, or a school buying for a whole class. **Do not delete a value just because it is unusual.** Find it, ask about it, and write down your decision.

```py data
import pandas as pd

orders = pd.read_csv("messy_orders.csv").drop_duplicates()
print(orders[orders["quantity"] > 50])
```

## Keep it in one function

Put your cleaning steps in a function. Then anyone can see exactly what you changed, and you can run it again next month.

```py data
import pandas as pd

def clean(path):
    df = pd.read_csv(path).drop_duplicates()
    df["city"] = df["city"].str.strip().str.title().fillna("Unknown")
    df["unit_price"] = pd.to_numeric(df["unit_price"].str.replace(",", ""))
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["quantity"])
    df["total"] = df["quantity"] * df["unit_price"]
    return df

orders = clean("messy_orders.csv")
print(orders[["order_id", "city", "product", "total"]])
```

## Practice

Change the `clean` function so that it also leaves out orders without a date. How many rows are left?
