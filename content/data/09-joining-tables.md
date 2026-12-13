---
title: Joining Tables
summary: Bring two tables together with merge, and check that no rows were lost or repeated.
quiz:
  - q: What does a join need?
    options: ["Two tables with the same number of rows", "A column whose values match in both tables", "Two files with the same name"]
    answer: 1
    why: The shared column (the key) tells pandas which rows belong together.
  - q: Which join keeps every row of the first table, even without a match?
    options: ["A left join", "An inner join", "No join does that"]
    answer: 0
    why: how="left" keeps all the rows on the left, and fills the gaps with NaN.
  - q: Your table had 300 rows before a join and 450 after it. What probably happened?
    options: ["pandas added random rows", "Nothing, this is normal", "The key is repeated in the second table"]
    answer: 2
    why: If a product appears twice in the second table, each of its orders is copied. Your totals would be too big.
---

The information you need is often in two places. Our sales file has prices, but the **cost** of each product is in another file.

```py data
import pandas as pd

products = pd.read_csv("products.csv")
print(products)
```

Both tables have a `product` column. That shared column is called the **key**.

## Join with merge

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
products = pd.read_csv("products.csv")
joined = sales.merge(products, on="product", how="left")
print(joined[["order_id", "product", "unit_price", "cost_price"]].head(4))
```

For each order, pandas looked up the product in the second table and added its cost.

## Left or inner?

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
products = pd.read_csv("products.csv")
print("Sales:", len(sales))
print("Left: ", len(sales.merge(products, on="product", how="left")))
print("Inner:", len(sales.merge(products, on="product", how="inner")))
```

- A **left** join keeps every order, even if the product is missing from the second table.
- An **inner** join keeps only the rows that match in both.

The inner join quietly lost some orders. If you had not checked, all your totals would be too low.

## Find what did not match

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
products = pd.read_csv("products.csv")
joined = sales.merge(products, on="product", how="left")
missing = joined[joined["cost_price"].isna()]
print(missing["product"].value_counts())
```

Nobody wrote down the cost of water bottles. That is a question for the shop owner, not something to guess.

## Protect yourself from repeats

Add `validate="many_to_one"`. It says: many orders can share a product, but each product may appear only **once** in the second table. If that is not true, pandas stops with an error instead of giving you wrong totals.

```py data
import pandas as pd

sales = pd.read_csv("shop_sales.csv")
products = pd.read_csv("products.csv")
joined = sales.merge(products, on="product", how="left", validate="many_to_one")
joined["profit"] = joined["quantity"] * (joined["unit_price"] - joined["cost_price"])

known = joined.dropna(subset=["profit"])
print(known.groupby("product")["profit"].sum().sort_values(ascending=False).round())
```

**Remember:** This is profit before rent, transport and salaries, and it leaves out water bottles. Say both things when you share the number.

## Stack tables with concat

If you have the same columns in two files, such as one file per month, put one under the other:

```py data
import pandas as pd

january = pd.DataFrame({"product": ["Pen pack"], "quantity": [40]})
february = pd.DataFrame({"product": ["Pen pack"], "quantity": [25]})
both = pd.concat([january, february], ignore_index=True)
print(both)
```

## Practice

Group the joined table by `supplier`. Which supplier's products bring in the most profit?
