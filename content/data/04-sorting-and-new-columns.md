---
title: Sorting and New Columns
summary: Work out new facts from the columns you have, then sort to find the top and the bottom.
quiz:
  - q: What does `sales["total"] = sales["quantity"] * sales["unit_price"]` do?
    options: ["Works out a total for every row and stores it in a new column", "Adds up the whole table to one number", "Changes the quantity column"]
    answer: 0
    why: pandas multiplies the two columns row by row.
  - q: How do you sort from largest to smallest?
    options: ["`sort_values(\"total\")`", "`sort_values(\"total\", ascending=False)`", "`max(\"total\")`"]
    answer: 1
    why: Sorting goes from smallest to largest unless you say ascending=False.
  - q: What does `sales.nlargest(3, "total")` return?
    options: ["The number 3", "The 3 smallest rows", "The 3 rows with the largest totals"]
    answer: 2
    why: nlargest is a short way to sort and take the top rows.
---

## Make a new column

Our data has a quantity and a unit price, but not the money each order brought in. We can work it out:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
print(sales[["product", "quantity", "unit_price", "total"]].head(3))
print(f"All sales: ₦{sales['total'].sum():,}")
```

There is no loop. pandas does the sum for **every row** at once. The `:,` in the f-string adds the commas that make big numbers readable.

## Sort

```py data
import pandas as pd

products = pd.read_csv("products.csv")
ranked = products.sort_values("cost_price", ascending=False)
print(ranked)
```

Look at the index on the left. Each row keeps its old label when it moves.

You can sort by two columns: first by city, then by the largest total inside each city.

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
ranked = sales.sort_values(["city", "total"], ascending=[True, False])
print(ranked[["city", "product", "total"]].head(4))
```

**Remember:** `sort_values` gives you a **new** table. The original stays in its old order unless you save the result in a variable.

## Top and bottom, the short way

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
print(sales.nlargest(3, "quantity")[["product", "quantity"]])
```

## Put rows into groups with a rule

`cut` turns numbers into labels, such as small, medium and large orders:

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales["total"] = sales["quantity"] * sales["unit_price"]
sales["size"] = pd.cut(sales["total"], bins=[0, 5000, 15000, 100000],
                       labels=["small", "medium", "large"])
print(sales["size"].value_counts())
```

Here "small" means up to ₦5,000, "medium" means above that and up to ₦15,000, and "large" is anything more. Always write down rules like these, because someone else might draw the lines in different places.

## Tidy the names

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
sales = sales.rename(columns={"unit_price": "price"})
sales = sales.drop(columns=["order_id", "category"])
print(list(sales.columns))
```

## Practice

Add a column called `discounted` that is 10% less than `total`. How much money would the shop lose if it gave everyone that discount?
