---
title: Selecting and Filtering
summary: Pick the columns you need and keep only the rows that answer your question.
quiz:
  - q: What does `sales[sales["city"] == "Lagos"]` do?
    options: ["Changes every city to Lagos", "Keeps only the rows where the city is Lagos", "Deletes the Lagos rows"]
    answer: 1
    why: The condition is True or False for each row, and only the True rows are kept.
  - q: How do you join two conditions that must both be true?
    options: ["`(a) & (b)`", "`a and b`", "`a + b`"]
    answer: 0
    why: pandas uses & for "and", and each condition needs its own brackets.
  - q: Which is the neatest way to keep rows from Lagos or Abuja?
    options: ["`sales[\"city\"] == \"Lagos\", \"Abuja\"`", "`sales[\"city\"] = [\"Lagos\", \"Abuja\"]`", "`sales[\"city\"].isin([\"Lagos\", \"Abuja\"])`"]
    answer: 2
    why: isin checks each value against a list.
---

## Choose columns

Use one name for one column, or a **list** of names for several. Notice the double square brackets.

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
small = sales[["city", "product", "quantity"]]
print(small.head(3))
```

## Keep some rows

To filter, write a condition inside the brackets:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
lagos = sales[sales["city"] == "Lagos"]
print("Orders from Lagos:", len(lagos))
print(lagos[["order_id", "city", "product"]].head(3))
```

How does that work? The condition makes a True or False answer for every row, and pandas keeps the True ones:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print((sales["city"] == "Lagos").head())
```

## More than one condition

Use `&` for **and**, and `|` for **or**. Put each condition in its own brackets.

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
big_bags = sales[(sales["product"] == "Backpack") & (sales["quantity"] >= 2)]
print("Orders of 2 or more backpacks:", len(big_bags))

cash_or_card = sales[(sales["payment"] == "Cash") | (sales["payment"] == "Card")]
print("Paid by cash or card:", len(cash_or_card))
```

**Watch out:** Python's own words `and` and `or` do not work here. pandas needs `&` and `|`, with brackets around each condition.

## Match a list, or a range

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
two_cities = sales[sales["city"].isin(["Abuja", "Enugu"])]
print("Abuja and Enugu:", len(two_cities))

middle = sales[sales["unit_price"].between(3000, 9000)]
print(list(middle["product"].unique()))

not_lagos = sales[~(sales["city"] == "Lagos")]
print("Not Lagos:", len(not_lagos))
```

`~` means **not**: it turns True into False and False into True.

## Rows and columns together

`loc` takes the rows first, then the columns:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
answer = sales.loc[sales["quantity"] > 22, ["order_id", "product", "quantity"]]
print(answer)
```

## Practice

Find the orders from Ibadan that were paid by transfer. How many are there?
